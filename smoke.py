import time
import urllib.request
import json

# Đợi các service khởi động hoàn tất
time.sleep(3)

# Kiểm tra Room Service
with urllib.request.urlopen("http://localhost:8001/rooms") as res:
    assert res.status == 200

# Kiểm tra Booking Service kết nối tới Room Service
req = urllib.request.Request(
    "http://localhost:8002/bookings",
    data=json.dumps({"room_id": "A101", "user": "sv01"}).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST",
)
with urllib.request.urlopen(req) as res:
    assert res.status in (200, 201)

print("Smoke test OK: Booking Service -> Room Service")