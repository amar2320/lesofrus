import streamlit as st
from streamlit_extras.let_it_rain import rain

# Page setup
st.set_page_config(page_title="For My Love 💖", page_icon="💌", layout="centered")

# Background style
page_bg = """
<style>
body {
    background: linear-gradient(135deg, #ffb6c1, #ffc0cb, #ffdde1);
    color: #4b0082;
    text-align: center;
    font-family: 'Comic Sans MS', cursive;
}
h1 {
    font-size: 50px;
}
img {
    border-radius: 20px;
    box-shadow: 0 0 20px pink;
}
audio {
    display: none;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# 🌸 Background music
music_html = """
<audio autoplay loop>
  <source src="music/love_song.mp3" type="audio/mp3">
</audio>
"""
st.markdown(music_html, unsafe_allow_html=True)

# 💖 Title and intro
st.title("💖 Hey my Love 💖")
st.write("I made this just for you... 🩷")

# 💞 Her photo
st.image("images/her_photo.jpg", caption="My Favorite Person 💕", use_container_width=True)

# 💬 Message section
st.subheader("You make my world brighter every single day 🌈")
st.write("Whenever I see you smile, everything feels right again. 💫")

# 🎁 Surprise animation
if st.button("Click for a surprise 🎁"):
    rain(
        emoji="💖",
        font_size=54,
        falling_speed=5,
        animation_length="infinite",
    )
    st.success("You’re my favorite person forever 💞")
