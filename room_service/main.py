from fastapi import FastAPI, HTTPException

app = FastAPI(title="Room Service")

ROOMS = [
    {"maPhong": "A101", "tenPhong": "Phòng A101", "sucChua": 40},
    {"maPhong": "A102", "tenPhong": "Phòng A102", "sucChua": 20},
    {"maPhong": "B201", "tenPhong": "Phòng A102", "sucChua": 35},
]

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/rooms")
def list_rooms(min_capacity: int = 1):
    return [r for r in ROOMS if r["sucChua"] >= min_capacity]

@app.get("/rooms/{code}")
def get_room(code: str):
    for room in ROOMS:
        if room["maPhong"] == code:
            return room
    raise HTTPException(404, "Không tìm thấy phòng")