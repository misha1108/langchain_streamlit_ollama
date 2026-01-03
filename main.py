import streamlit as st

from langchain_helper import generate_restaurant_name_and_items

st.title("Restaurant Name Generator")
cuisine = st.sidebar.selectbox("Pick a cuisine", ("Indian", "Mexican", "Thai", "American", "Italian"))

if cuisine:
    response = generate_restaurant_name_and_items(cuisine)
    st.header(response['restaurant_name'])
    menu_items = response['menu_items']

    st.write("***Menu Items***")
    for item in menu_items:
        st.write("-", item)