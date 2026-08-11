import requests                        
from langchain_core.tools import tool  
BASE_URL = "http://127.0.0.1:8000"


@tool #docstring 
def check_order_status(order_id: str) -> str:
    """Check the status of a customer order at Round Cafe.
    Use this tool when the customer asks about their order or delivery.
    Input: order_id — must be a 5-digit string like '12345'.
    """
    # تحقق إن الرقم 5 أرقام بالضبط
    if not order_id.isdigit() or len(order_id) != 5:
        return "invalid_order_id: رقم الطلب لازم يكون 5 أرقام بالضبط، مثل 12345"
    
    try:
        response = requests.get(f"{BASE_URL}/orders/{order_id}", timeout=5)
        return str(response.json())
    except Exception as e:
        return f"Error connecting to server: {str(e)}"

# — المخزون
@tool
def check_branch_inventory(branch_name: str, item_name: str) -> str:
    """
    Check if a menu item is available at a specific Round Cafe branch.
    Use this tool when the customer asks if an item is in stock at a branch.
    IMPORTANT: You must have BOTH branch_name AND item_name before calling this tool.
    branch_name options: Buraydah, Hittin, Al-Malqa, Al-Zahra, Riyadh Front, Jeddah Yacht Club.
    item_name options: Saffron Cake, V60, Spanish Latte, Cold Brew, Dates Pudding,
                       Flat White, Mini San Sebastian, Iced Matcha, Iced Hibiscus.
    Returns in_stock status and quantity remaining.
    """
    try:
      
        response = requests.get(
            f"{BASE_URL}/inventory/{branch_name}/{item_name}",
            timeout=5
        )
        return str(response.json())
    except Exception as e:
        return f"Error connecting to server: {str(e)}"

#  — VIP

@tool
def verify_vip_customer(phone_number: str) -> str:
    """
    Check if a customer is a VIP member at Round Cafe and view their loyalty points.
    Use this tool when the customer asks about VIP status, points, or free drink eligibility.
    Input: phone_number — must be a 10-digit Saudi number starting with 05, like '0511111111'.
    Returns VIP status, loyalty points, and free drink eligibility.
    """
    try:
        response = requests.get(f"{BASE_URL}/vip/{phone_number}", timeout=5)
        return str(response.json())
    except Exception as e:
        return f"Error connecting to server: {str(e)}"




tools = [check_order_status, check_branch_inventory, verify_vip_customer]
