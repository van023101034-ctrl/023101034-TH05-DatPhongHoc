import os
from datetime import datetime, time, timedelta
from zoneinfo import ZoneInfo
from uuid import uuid4
import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Booking Service")

ROOM_URL = os.getenv("ROOM_URL", "http://127.0.0.1:8001")
BOOKINGS = []
VN = ZoneInfo("Asia/Ho_Chi_Minh")

class BookingIn(BaseModel):
    maPhong: str
    batDau: datetime
    ketThuc: datetime
    soNguoi: int = Field(gt=0, strict=True)
    mucDich: str = Field(min_length=1, max_length=255)

@app.get("/health")
def health():
    return {"status": "ok"}

def fetch_room(code):
    try:
        response = httpx.get(f"{ROOM_URL}/rooms/{code}", timeout=3)
    except httpx.RequestError:
        raise HTTPException(503, "Room Service không khả dụng")
    if response.status_code == 404:
        raise HTTPException(404, "Không tìm thấy phòng")
    if response.status_code != 200:
        raise HTTPException(503, "Không lấy được thông tin phòng")
    return response.json()

def validate_time(b):
    start, end = b.batDau, b.ketThuc
    if start.tzinfo is None or end.tzinfo is None:
        raise HTTPException(400, "Cần múi giờ +07:00")
    start, end = start.astimezone(VN), end.astimezone(VN)
    if (start <= datetime.now(VN) or end <= start
            or start.date() != end.date()
            or end - start > timedelta(hours=4)
            or start.time() < time(7) or end.time() > time(21)):
        raise HTTPException(400, "Thời gian đặt phòng không hợp lệ")

@app.post("/bookings", status_code=201)
def create_booking(b: BookingIn):
    validate_time(b)
    if not b.mucDich.strip():
        raise HTTPException(400, "Nhập mục đích sử dụng")
    room = fetch_room(b.maPhong)
    if b.soNguoi > room["sucChua"]:
        raise HTTPException(400, "Số người vượt sức chứa")
    record = b.model_dump(mode="json")
    record.update(maPhieu=uuid4().hex[:12], maNguoiDat="SV01", trangThai="CHO_DUYET")
    BOOKINGS.append(record)
    return record

@app.get("/bookings")
def list_bookings():
    return BOOKINGS