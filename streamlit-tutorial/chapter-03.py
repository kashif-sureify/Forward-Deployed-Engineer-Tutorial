import streamlit as st

st.title("Chapter 03 Streamlit App")

col1, col2 = st.columns(2)

with col1:
    st.header("Batman")
    st.image("https://images.pexels.com/photos/30570312/pexels-photo-30570312.jpeg", width=200)
    st.write("The Dark Knight")
    vote1 = st.button("Vote for Batman")

with col2:
    st.header("Spider-Man")
    st.image("https://images.pexels.com/photos/38691365/pexels-photo-38691365.jpeg", width=200)
    st.write("The Friendly Neighborhood Hero")
    vote2 = st.button("Vote for Spider-Man")

if vote1:
    st.success("You voted for Batman!")

if vote2:
    st.success("You voted for Spider-Man!")
    
    
with st.expander("More Info"):
    st.write("""
             In this app, you can vote for your favorite superhero between Batman and Spider-Man. Click the button under each character to cast your vote. The results will be displayed immediately after voting.
             
             Batman is known for his detective skills, martial arts expertise, and high-tech gadgets. He operates in Gotham City and is often referred to as the Dark Knight.
             
             Spider-Man, on the other hand, is a young superhero with spider-like abilities, including wall-crawling and web-slinging. He protects New York City and is known for his witty personality.
             
             """)
    
    st.markdown("For more information about these superheroes, you can visit their [Wikipedia pages](https://en.wikipedia.org/wiki/Batman) and [Wikipedia pages](https://en.wikipedia.org/wiki/Spider-Man).")
    
    st.markdown('> Choose wisely and may the best superhero win!')
    
    st.info("Remember, your vote counts!")
    st.warning("Make sure to consider each hero's abilities and characteristics before voting.")
    