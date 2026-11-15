import streamlit as st

st.title("My Streamlit App")

if st.button("Click Me"):
    st.success("Thank you for visiting my app!")
    
agree = st.checkbox("I agree")

if agree:
    st.write("You agreed!")
    
fruits = st.radio("Select a fruit", ["Apple", "Banana", "Cherry", "Date", "Elderberry"])

st.write(f"You selected: {fruits}")


shakes = st.selectbox("Select a shake", ["Vanilla", "Chocolate", "Strawberry", "Mango"])

st.write(f"You selected: {shakes}")

rating = st.slider("Rate this app", 0, 5, 3)
st.write(f"You rated this app: {rating}")

comment = st.text_area("Leave a comment")
st.write(f"Your comment: {comment}")

shakes_cups = st.number_input("How many cups of shake?", min_value=1, max_value=10, value=1, step=1)
st.write(f"You selected: {shakes_cups} cups of shake")

name = st.text_input("Enter your name")
st.write(f"Your name: {name}")

dob = st.date_input("Enter your date of birth")
st.write(f"Your date of birth: {dob}")