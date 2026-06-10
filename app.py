import streamlit as st

st.title("주가 계산기")

first_rate = st.number_input("처음 등락률", value=1.0)
first_price = st.number_input("처음 등락금액", value=1.0)
expected_rate = st.number_input("기대 등락률", value=1.0)
current_price = st.number_input("현재 주가", value=1.0)

if st.button("계산하기"):
    expected_price = (first_price * expected_rate) / first_rate

    up_price = current_price + (expected_price - first_price)
    down_price = current_price - (expected_price - first_price)

    if expected_rate >= 0:
        st.write(f"{expected_rate}%에 따른 주가 : {up_price}")
    else:
        st.write(f"{expected_rate}%에 따른 주가 : {down_price}")
