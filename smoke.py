import time
import urllib.request
import json
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

# Đợi các service khởi động hoàn tất
time.sleep(3)

# 1. Kiểm tra Room Service
with urllib.request.urlopen("http://localhost:8001/rooms") as res:
    assert res.status == 200

# 2. Tạo thời gian hợp lệ (ngày mai, từ 08:00 đến 10:00 giờ Việt Nam)
vn = ZoneInfo("Asia/Ho_Chi_Minh")
tomorrow = datetime.now(vn) + timedelta(days=1)
bat_dau = tomorrow.replace(hour=8, minute=0, second=0, microsecond=0).isoformat()
ket_thuc = tomorrow.replace(hour=10, minute=0, second=0, microsecond=0).isoformat()

payload = {
    "maPhong": "B201",
    "batDau": bat_dau,
    "ketThuc": ket_thuc,
    "soNguoi": 20,
    "mucDich": "Kiem thu tich hop smoke test"
}

req = urllib.request.Request(
    "http://localhost:8002/bookings",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST",
)
with urllib.request.urlopen(req) as res:
    assert res.status == 201

print("Smoke test OK: Booking Service -> Room Service")