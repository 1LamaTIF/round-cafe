
import os
import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage
from agent.agent import create_bader_agent
 
from dotenv import load_dotenv
load_dotenv()
 #الصفحة
st.set_page_config(
    page_title="راوند كافيه | المساعد بدر",
    page_icon="☕",
    layout="centered"
)
 
# 3. CSS
st.markdown("""
<style>
    .stApp { background-color: #1e0f08 !important; }
    h1, h2, h3, p, span, label, .stMarkdown, .stText {
        color: #f5ebe6 !important;
        font-family: 'Arial', sans-serif;
    }
    .stChatMessage {
        background-color: #2e1810 !important;
        border-radius: 16px !important;
        border: 1px solid #5c3a21 !important;
        margin-bottom: 12px !important;
        padding: 4px !important;
    }
    .stChatInput textarea {
        background-color: #2e1810 !important;
        color: #f5ebe6 !important;
        border: 1px solid #8B4513 !important;
        border-radius: 12px !important;
    }
    [data-testid="stSidebar"] {
        background-color: #160a04 !important;
        border-right: 1px solid #5c3a21 !important;
    }
    .stAlert {
        background-color: #2e1810 !important;
        border: 1px solid #8B4513 !important;
        color: #f5ebe6 !important;
        border-radius: 10px !important;
    }
    hr { border-color: #5c3a21 !important; }
</style>
""", unsafe_allow_html=True)
 
# 4. الشريط الجانبي
with st.sidebar:
    st.markdown("<h2 style='color:#d4956a; text-align:center;'>☕ راوند كافيه</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color:#d7ccc8; text-align:center; font-size:13px;'>Round Cafe</p>", unsafe_allow_html=True)
    st.markdown("---")
 
    st.markdown("<p style='color:#d4956a; font-weight:bold;'>📞 أرقام التواصل</p>", unsafe_allow_html=True)
    st.info("920 236 502")
    st.markdown("---")
 
    st.markdown("<p style='color:#d4956a; font-weight:bold;'>📍 فروعنا</p>", unsafe_allow_html=True)
    st.markdown("""
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
            <span style="color:#f5ebe6;">حي النهضة - بريدة</span>
            <a href="https://maps.google.com/?q=Round+Cafe+Buraydah+Al+Nahdah" target="_blank"
   style="color:#d4956a; text-decoration:none; font-weight:bold;">
    📍 الموقع
</a>
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="color:#f5ebe6;">حي حطين - الرياض</span>
            <a href="https://maps.google.com" target="_blank" style="color:#d4956a; text-decoration:none; font-weight:bold;">📍 الموقع</a>
        </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
 
    st.markdown("<p style='color:#d4956a; font-weight:bold;'>🕐 أوقات العمل</p>", unsafe_allow_html=True)
    st.markdown("<p style='color:#f5ebe6;'>السبت - الخميس: 7ص - 12م</p>", unsafe_allow_html=True)
    st.markdown("<p style='color:#f5ebe6;'>الجمعة: 2م - 12م</p>", unsafe_allow_html=True)
 
# 5. العنوان الرئيسي
st.markdown("<h1 style='text-align:center; color:#d4956a; font-size:42px;'>راوند كافيه ☕</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#d7ccc8; font-size:18px;'>المساعد بدر</p>", unsafe_allow_html=True)
st.markdown("---")
 
# 6. تهيئة الذاكرة
if "agent" not in st.session_state:
    with st.spinner("جاري تحميل المساعد بدر..."):
        st.session_state.agent = create_bader_agent()
 
if "messages" not in st.session_state:
    st.session_state.messages = []
 
# 7. عرض رسائل المحادثة السابقة
for msg in st.session_state.messages:
    role = "user" if isinstance(msg, HumanMessage) else "assistant"
    with st.chat_message(role):
        st.write(msg.content)
 
# 8. استقبال سؤال العميل
user_query = st.chat_input("اكتب سؤالك هنا لبدر... ☕")
 
if user_query:
    with st.chat_message("user"):
        st.write(user_query)
    st.session_state.messages.append(HumanMessage(content=user_query))
 
    # 9. لو سأل عن المنيو — يعرض الصورة مباشرة
    if "منيو" in user_query or "menu" in user_query.lower() or "قائمة" in user_query:
        with st.chat_message("assistant"):
            st.write("هلا والله! تفضل منيو راوند كافيه ☕")
            
            try:
               st.image("api/assets/menu.jpg", caption="منيو راوند كافيه", use_container_width=True)
            except:
                st.write("عذراً، صورة المنيو غير متوفرة حالياً 🙏")
        output_text = "تم عرض المنيو"
 
    # 10. صمام الأمان
    elif any(word in user_query.lower() for word in ["طيار", "طيارات", "سيارة", "سيارات", "طبخ", "برمجة", "مباراة", "حرب", "ايفون"]):
        output_text = "يا هلا والله! ودي أفيدك بس أنا متخصص بخدمة راوند كافيه بس ☕ آمرني، تبيني أشيك لك على طلب أو منيو؟"
        with st.chat_message("assistant"):
            st.write(output_text)
 
    # 11. استدعاء الـ Agent
    else:
        with st.spinner("بدر يشيك لك على السيستم..."):
            try:
                result = st.session_state.agent.invoke({
                    "messages": st.session_state.messages
                })
                output_text = result["messages"][-1].content
            except Exception as e:
                import traceback
                st.error("❌ صار خطأ:")
                st.exception(e)
                traceback.print_exc()
                output_text = "صار خطأ في الاتصال، حاول مرة ثانية 🙏"
 
        with st.chat_message("assistant"):
            st.write(output_text)
 
    st.session_state.messages.append(AIMessage(content=output_text))