import streamlit as st

st.title("My Streamlit App")
st.subheader("Streamlit")
st.text("This is a simple Streamlit app.")
st.button("Click Me")
st.write("Thank you for visiting my app!")

color = st.selectbox("Select a color", ["Red", "Green", "Blue", "Yellow"])

st.write(f"You selected: {color}")

if color == "Red":
    st.error("Red is a bold color!")
elif color == "Green":
    st.success("Green is the color of nature.")
elif color == "Blue":
    st.info("Blue is calming and serene.")
elif color == "Yellow":
    st.warning("Yellow is bright and cheerful.")