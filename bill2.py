import streamlit as st

st.set_page_config(page_title="Grocery Store Multi-Page", layout="centered")

# Initialize session state data
if "products" not in st.session_state:
    st.session_state.products = []  # list of dicts: {"name": ..., "price": ...}
if "cart" not in st.session_state:
    st.session_state.cart = {}  # dict of item_name: quantity

# --- Navigation ---
page = st.sidebar.selectbox("Choose page", ["Shopkeeper (Add Items)", "Buyer (Shopping Cart)"])

# --- PAGE 1: Shopkeeper adds products ---
if page == "Shopkeeper (Add Items)":
    st.title("🛒 Shopkeeper Panel - Add Products")
    with st.form("add_product_form"):
        name = st.text_input("Product Name")
        price = st.number_input("Price (in $)", min_value=0.01, format="%.2f")
        submitted = st.form_submit_button("Add Product")
        if submitted:
            if name.strip() == "":
                st.error("Product name cannot be empty")
            else:
                # Check if product already exists
                exists = False
                for p in st.session_state.products:
                    if p["name"].lower() == name.strip().lower():
                        exists = True
                        break
                if exists:
                    st.error("Product already exists!")
                else:
                    st.session_state.products.append({"name": name.strip(), "price": price})
                    st.success(f"Product '{name.strip()}' added successfully!")

    st.markdown("---")
    st.subheader("Current Products")
    if st.session_state.products:
        for p in st.session_state.products:
            st.write(f"- {p['name']} — ${p['price']:.2f}")
    else:
        st.info("No products added yet.")

# --- PAGE 2: Buyer shopping and billing ---
else:
    st.title("🛍️ Buyer Panel - Shop & Bill")

    if not st.session_state.products:
        st.warning("Shopkeeper hasn't added any products yet.")
    else:
        st.subheader("Available Products")

        # Show products with quantity selector and Add button
        for p in st.session_state.products:
            col1, col2, col3 = st.columns([3, 2, 3])
            with col1:
                st.write(p["name"])
            with col2:
                st.write(f"${p['price']:.2f}")
            with col3:
                qty = st.number_input(f"Qty for {p['name']}", min_value=0, max_value=100, key=f"qty_{p['name']}")
                if qty > 0:
                    st.session_state.cart[p["name"]] = qty
                elif p["name"] in st.session_state.cart:
                    del st.session_state.cart[p["name"]]

        st.markdown("---")
        st.subheader("🛒 Your Cart")

        if not st.session_state.cart:
            st.info("Your cart is empty.")
        else:
            total = 0
            for item_name, qty in st.session_state.cart.items():
                # find price
                price = next(p["price"] for p in st.session_state.products if p["name"] == item_name)
                cost = price * qty
                total += cost
                st.write(f"{item_name} — Qty: {qty} — ${cost:.2f}")

            st.write(f"### Total Bill: ${total:.2f}")

        if st.button("Clear Cart"):
            st.session_state.cart = {}
            st.success("Cart cleared.")
