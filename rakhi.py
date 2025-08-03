import streamlit as st
from PIL import Image
import os
import urllib.parse

# ---------- Page Configuration ----------
st.set_page_config(page_title="Rakhi Season", layout="wide")

# ---------- Custom Styles ----------
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Roboto:wght@300;500&display=swap');

    .title {
        font-family: 'Great Vibes', cursive;
        font-size: 64px;
        text-align: center;
        color: #ff4b4b;
        margin-bottom: 0;
    }

    .subtitle {
        font-family: 'Roboto', sans-serif;
        font-size: 20px;
        text-align: center;
        color: #444;
        margin-top: 5px;
    }

    .price {
        font-family: 'Roboto', sans-serif;
        font-size: 16px;
        color: #ff7f50;
        text-align: center;
        margin-top: 6px;
        margin-bottom: 4px;
    }

    .footer {
        font-family: 'Great Vibes', cursive;
        font-size: 36px;
        text-align: center;
        color: #b30059;
        margin-top: 50px;
    }

    hr {
        border: none;
        height: 2px;
        background-color: #ffcccc;
        margin: 20px 0;
    }

    .contact {
        text-align: center;
        font-family: 'Roboto', sans-serif;
        margin-top: 10px;
        font-size: 16px;
    }

    .stButton>button {
        background-color: #ff4b4b;
        color: white;
        border-radius: 8px;
        width: 100%;
        font-weight: bold;
        margin-top: 5px;
    }
    </style>
""", unsafe_allow_html=True)

# ---------- Title ----------
st.markdown('<div class="title">Rakhi season already?</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Celebrate this Rakhi with love, laughter, and the most adorable Rakhi\'s and bracelet collection.</div>', unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# ---------- Initialize Cart ----------
if "cart" not in st.session_state:
    st.session_state.cart = []

# ---------- Rakhi Setup ----------
image_folder = "images"
image_files = sorted([f for f in os.listdir(image_folder) if f.lower().endswith((".png", ".jpg", ".jpeg", ".gif"))])[:30]

rakhi_prices = [
    "₹40", "₹210", "₹300", "₹40", "₹50", "₹170", "₹220", "₹220", "₹185", "₹125",
    "₹70", "₹40", "₹65", "₹85", "₹85", "₹85", "₹70", "₹35", "₹135", "₹40",
    "₹60", "₹60", "₹300", "₹85", "₹15", "₹35", "₹40", "₹15", "₹45", "₹230"
]

# ---------- Cache Images to Improve Speed ----------
@st.cache_resource
def load_images():
    loaded = []
    for file in image_files:
        path = os.path.join(image_folder, file)
        loaded.append(Image.open(path))
    return loaded

images = load_images()

# ---------- Display All Rakhis ----------
cols = st.columns(4, gap="small")

for i, (img, price) in enumerate(zip(images, rakhi_prices)):
    with cols[i % 4]:
        st.image(img, use_container_width=True)
        st.markdown(f'<div class="price">Price: {price}</div>', unsafe_allow_html=True)
        if st.button(f"Add to Cart 🛒", key=f"btn_{i}"):
            if (i + 1, price) not in st.session_state.cart:
                st.session_state.cart.append((i + 1, price))
                st.success(f"Added Rakhi {i+1} to cart!")

# ---------- Cart Display ----------
st.markdown("---")
st.header("🛒 Your Cart")

cart_list = st.session_state.cart
if cart_list:
    for rakhi_id, price in cart_list:
        st.write(f"🎁 Rakhi {rakhi_id} - {price}")

    # WhatsApp order message
    items = "\n".join([f"Rakhi {id} - {price}" for id, price in cart_list])
    message = f"I want to order the following Rakhis:\n{items}"
    encoded_message = urllib.parse.quote(message)
    whatsapp_url = f"https://wa.me/918123804503?text={encoded_message}"

    # WhatsApp order button
    st.markdown(
        f"""
        <a href="{whatsapp_url}" target="_blank">
            <button style="
                background-color:#25D366;
                color:white;
                padding:12px 24px;
                font-size:18px;
                border:none;
                border-radius:8px;
                cursor:pointer;
                margin-top: 20px;">
                📦 Place Order on WhatsApp
            </button>
        </a>
        """,
        unsafe_allow_html=True
    )
else:
    st.write("🛒 Your cart is empty.")

# ---------- Footer ----------
st.markdown('<div class="footer">Happy Raksha Bandhan to you and your family!</div>', unsafe_allow_html=True)
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown(
    '<div class="contact">📞 Contact us on WhatsApp: <a href="https://wa.me/918123804503" target="_blank">+91 81238 04503</a></div>',
    unsafe_allow_html=True
)
