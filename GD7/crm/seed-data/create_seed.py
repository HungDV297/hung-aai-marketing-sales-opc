#!/usr/bin/env python3
"""Generate 4 seed CSV files for GD7 EspoCRM staging."""
import csv, os, random

OUT = "/root/NhanVien/LinhAn/PhongMarketingSales/GD7/crm/seed-data"
os.makedirs(OUT, exist_ok=True)

random.seed(42)

# ── Vietnamese name pools ──
HO = ["Nguyễn","Trần","Lê","Phạm","Hoàng","Huỳnh","Vũ","Võ","Đặng","Bùi","Đỗ","Hồ","Ngô","Dương","Lý"]
DEM = ["Văn","Thị","Minh","Quốc","Hữu","Công","Đức","Thanh","Bích","Ngọc","Kim","Xuân","Mỹ","Anh","Phương"]
TEN = ["An","Bình","Cường","Dũng","Giang","Hà","Hải","Hiền","Hoa","Hùng","Hương","Khanh","Lan","Liên","Linh","Long","Mai","Minh","Nam","Ngọc","Phúc","Phương","Quân","Quỳnh","Sơn","Tâm","Thảo","Thắng","Trang","Tùng","Tuấ","Tú","Vân","Yến","Khánh","Phát","Đạt","Thư","Lợi","Thành"]

def fake_name():
    return f"{random.choice(HO)} {random.choice(DEM)} {random.choice(TEN)}"

def fake_email(name):
    return name.lower().replace(" ",".")+"@fakemail.demo"

def fake_phone():
    return f"0{random.randint(100,999)}.{random.randint(100,999)}.{random.randint(100,999)}"

SOURCES = ["Web Site","LinkedIn","Email","Campaign","Referral","Facebook","Google","Zalo"]
STATUSES = ["New","Contacted","Qualified","Disqualified","Junk"]
STAGES = ["Qualification","Proposal","Negotiation","Closed Won","Closed Lost"]
INDUSTRIES = ["Công nghệ","Tài chính","Bảo hiểm","Y tế","Giáo dục","Bán lẻ","Sản xuất","Bất động sản","Logistics","Viễn thông"]
ONBOARDING = ["Not Started","In Progress","Completed"]

# ===== 1. SAMPLE_LEADS.csv (50 dòng) =====
lead_real = ["6a33f6701f7578f4c","6a33f651dbfd03a16","6a33f65180435e4c3"]
lead_fake = [f"6a33f7a{str(i).zfill(13)}" for i in range(1, 48)]  # 47 fake IDs
lead_ids = lead_real + lead_fake  # 50 total

rows = []
for lid in lead_ids:
    n = fake_name()
    rows.append([lid, n, fake_email(n), fake_phone(),
                 random.choice(SOURCES),
                 random.choice(STATUSES),
                 random.randint(1,100)])

with open(os.path.join(OUT,"SAMPLE_LEADS.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["lead_id","full_name","email_masked","phone_masked","source","status","score"])
    w.writerows(rows)
print(f"SAMPLE_LEADS.csv: {len(rows)} rows")

# ===== 2. SAMPLE_CONTACTS.csv (10 dòng) =====
contact_real = ["6a33f5abc7847cd8e","6a33f5aa5f009997d","6a33f59dd7f866c58","e54ef0a3c92eb3dd7","92da4c529694dd120"]
contact_fake = [f"6a33f5b{str(i).zfill(13)}" for i in range(1, 6)]
contact_ids = contact_real + contact_fake

account_pool = ["6a33f583b35c1d1b8","6a33f57bc03837e26","6a33f57a70218b734","da43f4b9567b80d65","1ae8eec44ab6db775",
                "6a33f5c0a111111111","6a33f5c0b222222222","6a33f5c0c333333333","6a33f5c0d444444444","6a33f5c0e555555555"]
TITLES = ["Giám đốc Kinh doanh","Trưởng phòng Marketing","Chuyên viên Phân tích","Quản lý Sản phẩm","Giám đốc Vận hành",
          "Trưởng nhóm Bán hàng","Chuyên viên Tư vấn","Giám đốc Công nghệ","Quản lý Đối tác","Giám đốc Tài chính"]

rows = []
for i, cid in enumerate(contact_ids):
    n = fake_name()
    rows.append([cid, n, fake_email(n), fake_phone(),
                 account_pool[i], TITLES[i]])

with open(os.path.join(OUT,"SAMPLE_CONTACTS.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["contact_id","full_name","email_masked","phone_masked","account_id","title"])
    w.writerows(rows)
print(f"SAMPLE_CONTACTS.csv: {len(rows)} rows")

# ===== 3. SAMPLE_OPPORTUNITIES.csv (10 dòng) =====
opp_real = ["6a33f5c23bd192124","6a33f5c0e5c6ca004","6a33f5b910cc19dfd","6a33f5b7bac39400f",
            "78c7aa6f87374a35c","6db2934da044d7ece","3dacbdf1da6eb4020"]
opp_fake = [f"6a33f5d{str(i).zfill(13)}" for i in range(1, 4)]
opp_ids = opp_real + opp_fake

all_accounts = account_pool  # reuse
all_leads = lead_ids  # reuse

OPP_NAMES = ["Giải pháp CRM Doanh nghiệp","Nền tảng Marketing Automation","Hệ thống Quản lý Bán hàng",
             "Phần mềm CSKH","Dịch vụ Tư vấn Chuyển đổi Số","Gói Phân tích Dữ liệu",
             "Triển khai ERP","Nâng cấp Hạ tầng CNTT","Giải pháp Bảo mật","Dịch vụ Đám mây"]

rows = []
for i, oid in enumerate(opp_ids):
    rows.append([oid, OPP_NAMES[i], random.choice(STAGES),
                 random.randint(50000, 5000000),
                 random.choice(all_accounts),
                 random.choice(all_leads)])

with open(os.path.join(OUT,"SAMPLE_OPPORTUNITIES.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["opportunity_id","name","stage","amount","account_id","lead_id"])
    w.writerows(rows)
print(f"SAMPLE_OPPORTUNITIES.csv: {len(rows)} rows")

# ===== 4. SAMPLE_CUSTOMERS.csv (10 dòng) =====
cust_real = ["da43f4b9567b80d65","1ae8eec44ab6db775","6a33f57a70218b734","6a33f57bc03837e26","6a33f583b35c1d1b8"]
cust_fake = [f"6a33f5e{str(i).zfill(13)}" for i in range(1, 6)]
cust_ids = cust_real + cust_fake

COMPANIES = ["Tập đoàn FPT","VNG Corporation","VCCorp","VNPT Group","Vietcombank",
             "MB Bank","Techcombank","Viettel Group","Masan Group","Thế Giới Di Động"]

rows = []
for i, cid in enumerate(cust_ids):
    rows.append([cid, COMPANIES[i], random.choice(INDUSTRIES),
                 random.randint(1,10), random.choice(ONBOARDING),
                 random.choice(all_accounts)])

with open(os.path.join(OUT,"SAMPLE_CUSTOMERS.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["customer_id","company_name","industry","health_score","onboarding_status","account_id"])
    w.writerows(rows)
print(f"SAMPLE_CUSTOMERS.csv: {len(rows)} rows")

print("✅ All 4 seed CSV files created successfully.")
