from datetime import datetime, timedelta
from fastapi.testclient import TestClient
from room_service.main import app as room_app
from booking_service import main as booking

rooms = TestClient(room_app)
client = TestClient(booking.app)

def payload(count=30):
    start = (datetime.now(booking.VN) + timedelta(days=1)).replace(
        hour=11, minute=0, second=0, microsecond=0
    )
    return dict(
        maPhong="A101",
        batDau=start.isoformat(),
        ketThuc=(start + timedelta(hours=1)).isoformat(),
        soNguoi=count,
        mucDich="Hoc nhom"
    )

def test_rooms():
    assert rooms.get("/rooms?min_capacity=30").json()[0]["maPhong"] == "A101"
    assert rooms.get("/rooms/X999").status_code == 404

def test_booking(monkeypatch):
    monkeypatch.setattr(booking, "fetch_room", lambda code: {"sucChua": 40})
    booking.BOOKINGS.clear()
    response = client.post("/bookings", json=payload())
    assert response.status_code == 201
    assert response.json()["trangThai"] == "CHO_DUYET"
    assert len(client.get("/bookings").json()) == 1

def test_capacity(monkeypatch):
    monkeypatch.setattr(booking, "fetch_room", lambda code: {"sucChua": 40})
    booking.BOOKINGS.clear()
    assert client.post("/bookings", json=payload(50)).status_code == 400
    assert not booking.BOOKINGS

def test_time():
    data = payload()
    data["ketThuc"] = data["batDau"]
    assert client.post("/bookings", json=data).status_code == 400
from fastapi.testclient import TestClient
from room_service.main import app as room_app

def test_room_b201_capacity():
    client = TestClient(room_app)
    res = client.get("/rooms/B201")
    assert res.status_code == 200
    assert res.json()["sucChua"] == 35