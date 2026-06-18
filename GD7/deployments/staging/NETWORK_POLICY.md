# -*- coding: utf-8 -*-

# CHÍNH SÁCH MẠNG — NETWORK POLICY
# EspoCRM Staging — Marketing & Sales OPC

> **Phiên bản:** 1.0
> **Ngày tạo:** 18/06/2026
> **Áp dụng cho:** Môi trường Staging
> **Phê duyệt:** LinhAn (Orchestrator)

---

## 1. Nguyên tắc tổng quan

- **Internal only:** PHP Server và PostgreSQL chỉ listen trên `127.0.0.1`.
- **HTTPS bắt buộc:** Mọi truy cập từ bên ngoài đều qua Caddy với TLS.
- **Basic Auth:** Tất cả request đến staging đều yêu cầu xác thực Basic Auth.
- **Không public DB:** PostgreSQL KHÔNG được expose ra ngoài.

---

## 2. Ma trận luồng mạng

| Từ → Đến                    | Giao thức | Cổng  | Cho phép | Ghi chú                         |
|-----------------------------|-----------|-------|----------|---------------------------------|
| Internet → Caddy            | HTTPS     | 443   | ✅ Có   | Có Basic Auth + TLS             |
| Caddy → PHP Server          | HTTP      | 8082  | ✅ Có   | Internal loopback, 127.0.0.1    |
| PHP Server → PostgreSQL     | TCP       | 5432  | ✅ Có   | Internal loopback, 127.0.0.1    |
| Hermes → PHP Server         | HTTP      | 8082  | ✅ Có   | MCP Minimal gọi API nội bộ      |
| Internet → PHP Server       | HTTP      | 8082  | ❌ Không| Firewall block                  |
| Internet → PostgreSQL       | TCP       | 5432  | ❌ Không| Firewall block                  |
| PHP Server → Internet       | HTTP/HTTPS| *     | ⚠️ Hạn chế | Chỉ gọi webhook nếu cấu hình  |

---

## 3. Firewall Rules (iptables / nftables)

### 3.1 Quy tắc cơ bản

```bash
# Mặc định DROP INPUT
iptables -P INPUT DROP

# Cho phép loopback
iptables -A INPUT -i lo -j ACCEPT

# Cho phép SSH (quản trị)
iptables -A INPUT -p tcp --dport 22 -j ACCEPT

# Cho phép HTTPS từ Internet
iptables -A INPUT -p tcp --dport 443 -j ACCEPT

# Chỉ cho phép HTTP nội bộ
iptables -A INPUT -p tcp --dport 8082 -s 127.0.0.1 -j ACCEPT
iptables -A INPUT -p tcp --dport 8082 -j DROP

# Chỉ cho phép PostgreSQL nội bộ
iptables -A INPUT -p tcp --dport 5432 -s 127.0.0.1 -j ACCEPT
iptables -A INPUT -p tcp --dport 5432 -j DROP

# Cho phép kết nối đã thiết lập
iptables -A INPUT -m state --state ESTABLISHED,RELATED -j ACCEPT
```

### 3.2 Lưu rules

```bash
# Debian/Ubuntu
iptables-save > /etc/iptables/rules.v4
```

---

## 4. Cấu hình Caddy (Caddyfile)

Đoạn Caddyfile cho staging:

```
crm-staging.dinhvanhung.com {
    encode gzip

    header {
        X-Content-Type-Options nosniff
        Referrer-Policy no-referrer
        X-Frame-Options DENY
        X-XSS-Protection "1; mode=block"
    }

    basicauth {
        admin $2a$14$HASHED_PASSWORD_HERE
    }

    reverse_proxy 127.0.0.1:8082
}
```

### 4.1 Giải thích

| Directive         | Mục đích                                        |
|-------------------|-------------------------------------------------|
| `encode gzip`     | Nén response                                    |
| `basicauth`       | Yêu cầu tên đăng nhập + mật khẩu               |
| `reverse_proxy`   | Chuyển tiếp request đến PHP Server              |
| `X-Frame-Options` | Chống clickjacking                              |
| `X-XSS-Protection`| Chống XSS                                       |

---

## 5. Giới hạn kết nối

### 5.1 Rate Limiting (Caddy)

Thêm vào Caddyfile nếu cần:

```
crm-staging.dinhvanhung.com {
    rate_limit {
        zone dynamic {
            match {path}
            key {host}{path}
            rate 10 r/s
            burst 20
        }
    }
}
```

### 5.2 Resource Limits (systemd)

```ini
# /etc/systemd/system/espocrm-php.service
[Service]
CPUQuota=50%
MemoryMax=512M
MemoryHigh=384M
```

---

## 6. TLS/SSL

- **Chứng chỉ:** Let's Encrypt (tự động qua Caddy).
- **Renew:** Caddy tự động renew.
- **Minimum TLS:** TLS 1.2.

---

## 7. Kiểm tra bảo mật mạng

### 7.1 Kiểm tra cổng mở

```bash
# Kiểm tra cổng đang listen
ss -tlnp | grep -E '(8082|5432|443)'

# Quét từ ngoài (trên máy khác)
nmap -p 443,8082,5432 crm-staging.dinhvanhung.com
# Kỳ vọng: 443 OPEN, 8082 FILTERED, 5432 FILTERED
```

### 7.2 Kiểm tra Basic Auth

```bash
# Không có auth → 401
curl -s -o /dev/null -w "%{http_code}" https://crm-staging.dinhvanhung.com
# Kỳ vọng: 401

# Có auth → 200
curl -s -o /dev/null -w "%{http_code}" \
  -u admin:password https://crm-staging.dinhvanhung.com
# Kỳ vọng: 200
```

---

## 8. Audit Network

Tất cả thay đổi cấu hình mạng PHẢI được ghi vào audit log:
- Thời gian thay đổi
- Người thực hiện
- Rule cũ → Rule mới
- Lý do thay đổi

---
