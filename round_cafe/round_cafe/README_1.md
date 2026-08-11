# ☕ Round Cafe — Autonomous Agent

> An AI-powered customer service assistant for Round Cafe, built with FastAPI, LangChain, and Streamlit.

---
## 📸 User Interface

![UI Screenshot](assets/ui.png)

## 🚀 Project Overview

I upgraded **Bader** from a simple chatbot into a fully autonomous AI agent. Bader can now check live inventory, look up order statuses, and verify VIP memberships by interacting with a mock backend API I built using FastAPI.

The agent uses **LangChain tools** to decide — on its own — which tool to call based on the customer's message, then responds in natural Saudi dialect.

---

## 🏗️ Project Structure

```
round_cafe/
├── api/
│   ├── main.py               # FastAPI backend with 3 REST endpoints
│   ├── __init__.py
│   └── data/
│       ├── orders.json       # Mock order data
│       ├── inventory.json    # Mock inventory data per branch
│       └── vip_customers.json# Mock VIP customer data
├── agent/
│   ├── tools.py              # 3 LangChain @tool functions
│   ├── agent.py              # ChatGroq + create_react_agent
│   └── __init__.py
├── assets/
│   └── menu.jpg              # Cafe menu image
├── streamlit_app.py          # Chat UI with session memory
├── .env                      # API key (not pushed to GitHub)
├── requirements.txt
└── README.md
```

---

## ⚙️ How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set up your Groq API key
Create a `.env` file in the root folder:
```
GROQ_API_KEY=your_groq_api_key_here
```
Get a free key at: https://console.groq.com

### 3. Start the FastAPI backend — Terminal 1
```bash
python -m uvicorn api.main:app --reload
```
API docs available at: http://127.0.0.1:8000/docs

### 4. Start the Streamlit app — Terminal 2
```bash
python -m streamlit run streamlit_app.py
```
Open in browser: http://localhost:8501

---

## 🔌 API Endpoints

| Endpoint | Method | Input | Example |
|---|---|---|---|
| `/orders/{order_id}` | GET | 5-digit string | `/orders/12345` |
| `/inventory/{branch}/{item}` | GET | branch + item name | `/inventory/Buraydah/Saffron Cake` |
| `/vip/{phone_number}` | GET | 10-digit number starting with 05 | `/vip/0511111111` |

**Validation rules:**
- Invalid input → HTTP `400` with a clear JSON error message
- Data not found → HTTP `200` with `{"found": false, "message": "..."}` (by design, so the agent can handle the response gracefully)

---

## 🧪 Test Queries & Agent Responses

### ✅ Order Status — Found
**Query:** وش وضع طلبي رقم 12345؟

**Tool called:** `check_order_status("12345")`

**API response:**
```json
{"status": "Out for Delivery", "driver_name": "Ahmed"}
```
**Bader's response:**
> هلا والله! طلبك رقم 12345 في الطريق إليك مع السائق Ahmed، يوصلك قريب إن شاء الله ☕

---

### ✅ Order Status — Not Found
**Query:** شيك على طلب رقم 11111

**Tool called:** `check_order_status("11111")`

**API response:**
```json
{"found": false, "message": "Order not found"}
```
**Bader's response:**
> ما لقيت طلب بهذا الرقم، تأكد من الرقم وحاول مرة ثانية 🙏

---

### ✅ Inventory — In Stock
**Query:** عندكم كيك الزعفران في فرع بريدة؟

**Tool called:** `check_branch_inventory("Buraydah", "Saffron Cake")`

**API response:**
```json
{"in_stock": true, "quantity_remaining": 4}
```
**Bader's response:**
> إي والله متوفر كيك الزعفران بفرع بريدة، باقي منه 4 قطع بس سارعي 🎂

---

### ✅ Inventory — Out of Stock
**Query:** عندكم كيك الزعفران في فرع الملقا؟

**Tool called:** `check_branch_inventory("Al-Malqa", "Saffron Cake")`

**API response:**
```json
{"in_stock": false, "quantity_remaining": 0}
```
**Bader's response:**
> للأسف كيك الزعفران ما متوفر في فرع الملقا حالياً 😔

---

### ✅ VIP — Member with Free Drink
**Query:** رقمي 0511111111 عندي نقاط؟

**Tool called:** `verify_vip_customer("0511111111")`

**API response:**
```json
{"is_vip": true, "loyalty_points": 450, "free_drink_eligible": true}
```
**Bader's response:**
> يا هلا بعميلنا المميز! رصيدك 450 نقطة وأبشر أنت مؤهل لمشروب مجاني 🎉

---

### ✅ VIP — Not Registered
**Query:** رقمي 0599999999 أنا VIP؟

**Tool called:** `verify_vip_customer("0599999999")`

**API response:**
```json
{"is_vip": false, "loyalty_points": 0, "free_drink_eligible": false}
```
**Bader's response:**
> ما لقيت رقمك في قاعدة بيانات الـ VIP، تقدر تسجّل عن طريق التواصل معنا 😊

---

### ✅ Memory — Follow-up Question
**Query 1:** عندكم كولد برو في جدة يخت كلوب؟

**Query 2:** وكم الكمية الباقية؟

Bader remembers the context from the previous message and answers without needing the branch or item to be repeated. ✅

---

### ✅ Out of Scope
**Query:** وش رأيك في كرة القدم؟

**Bader's response:**
> يا هلا والله! ودي أفيدك بس أنا متخصص بخدمة راوند كافيه بس ☕

---

### ✅ Menu
**Query:** عندكم منيو؟

Bader displays the cafe menu image directly in the chat. ✅

---

## 🤖 Model Choice & Parameters

| Setting | Value | Reason |
|---|---|---|
| Model | `llama3-8b-8192` | Fast tool calling, free on Groq, sufficient for customer service tasks |
| Temperature | `0` | Deterministic responses — prevents hallucination |
| Provider | Groq | Low latency, free tier available |

---

## 💡 Assumptions

- FastAPI runs locally on `http://127.0.0.1:8000`
- All data is read-only — no write operations
- Branch and item names are case-sensitive in the API
- The agent automatically translates Arabic names to English via the system prompt
- Conversation memory is stored in `st.session_state.messages` for the duration of the session

---

## 📦 Requirements

```
fastapi
uvicorn
requests
langchain-groq
langgraph
streamlit
python-dotenv
```
