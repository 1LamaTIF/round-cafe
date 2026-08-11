import json       
import re         
from pathlib import Path  

from fastapi import FastAPI              
from fastapi.responses import JSONResponse  

DATA_DIR = Path(__file__).parent / "data"

app= FastAPI(title="Round Cafe Mock Backend")


def _load_json(filename: str) -> dict:
    with open(DATA_DIR / filename, "r", encoding="utf-8") as f:
        return json.load(f)

ORDERS = _load_json("orders.json")
INVENTORY = _load_json("inventory.json")
VIP_CUSTOMERS = _load_json("vip_customers.json")


# Endpoint 1 — حالة الطلب
# المسار: GET /orders/{order_id}
# المدخل: رقم طلب من 5 أرقام

@app.get("/orders/{order_id}")
def get_order_status(order_id: str):
    # التحقق: = order_id فيه بالضبط 5 أرقام؟
    # \d = رقم (0-9) ، {5} = بالضبط 5 مرات
    if not re.fullmatch(r"\d{5}", order_id):
        return JSONResponse(
            status_code=400,  # خطأ في المدخلات
            content={"error": "order_id must be a 5-digit number"}
        )

    order = ORDERS.get(order_id)

    if order is None:
        return {"found": False, "message": "Order not found"}

    return order  
# Endpoint 2 — المخزون
# المسار: GET /inventory/{branch_name}/{item_name}
# المدخل: اسم الفرع + اسم المنتج (path parameters)
# app.get("/inventory/{branch_name}/{item_name}")
def get_inventory(branch_name: str, item_name: str):
    # البحث بخطوتين: أول الفرع، بعدين المنتج جوّاه
    branch = INVENTORY.get(branch_name)
    if branch is None:
        return {"found": False, "message": "Branch or item not found"}

    item = branch.get(item_name)
    if item is None:
        return {"found": False, "message": "Branch or item not found"}

    return item


# Endpoint 3 — VIP
# المسار: GET /vip/{phone_number}
# المدخل: رقم جوال 10 أرقام يبدأ بـ 05

@app.get("/vip/{phone_number}")
def get_vip_status(phone_number: str):
    # التحقق: يبدأ بـ 05 ويكون 10 أرقام بالضبط
    if not re.fullmatch(r"05\d{8}", phone_number):
        return JSONResponse(
            status_code=400,
            content={"error": "phone_number must be a 10-digit number starting with 05"}
        )

    customer = VIP_CUSTOMERS.get(phone_number)
    if customer is None:
        return {"found": False, "message": "Customer not in VIP database"}

    return customer


@app.get("/")
def root():
    return {"message": "Round Cafe backend is running! Visit /docs for API documentation."}
