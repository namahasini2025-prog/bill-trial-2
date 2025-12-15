import streamlit as st

st.set_page_config(page_title="Grocery Store", page_icon="🛒")

st.title("🛒 Grocery Store")

# Products list
products = [
    {"name": "Apple 🍎", "price": 1.5},
    {"name": "Banana 🍌", "price": 0.8},
    {"name": "Milk 🥛", "price": 2.0},
    {"name": "Bread 🍞", "price": 2.5},
    {"name": "Eggs 🥚", "price": 3.0},
]

# Initialize cart
if "cart" not in st.session_state:
    st.session_state.cart = []

st.subheader("🧾 Products")

# Display products
for product in products:
    col1, col2, col3 = st.columns([3, 2, 2])

    with col1:
        st.write(product["name"])
    with col2:
        st.write(f"$ {product['price']}")
    with col3:
        if st.button("Add to Cart", key=product["name"]):
            st.session_state.cart.append(product)
            st.success(f"Added {product['name']}")

st.divider()

# Cart section
st.subheader("🛍️ Your Cart")

total = 0
if st.session_state.cart:
    for item in st.session_state.cart:
        st.write(f"- {item['name']} — $ {item['price']}")
        total += item["price"]

    st.write(f"### 💵 Total: $ {total}")
else:
    st.info("Your cart is empty")

# Clear cart button
if st.button("Clear Cart"):
    st.session_state.cart = []
    st.success("Cart cleared!")
