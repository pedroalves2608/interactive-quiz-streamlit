import streamlit as st
import time

st.title('Hello, FIAP!')
st.write('Let\'s Rock the Future!')

# Input widgets

# Text Input
name = st.text_input("Enter your name:")
if name:
    st.write(f"Hello, {name}!")

# Text Area
comment = st.text_area("Leave your comment:")
if comment:
    st.write(f"Comment submitted: {comment}")

# Numeric Input
age = st.number_input("Enter your age:", min_value=8, max_value=128, value=25)
st.write(f"Age entered: {age}")

# File Uploader
file = st.file_uploader("Upload a text file:", type=["txt"])
if file is not None:
    content = file.read().decode("utf-8")
    st.write(content)

# Button
if st.button("Click here"):
    st.write("You clicked the button!")

# Checkbox
accept = st.checkbox("I accept the terms and conditions.")
if accept:
    st.write("Thank you for accepting the terms!")

# Radio Buttons
color = st.radio("Choose your favorite color:", ["Blue", "Green", "Red"])
st.write(f"You chose: {color}")

# Selectbox
fruit = st.selectbox("Choose a fruit:", ["Apple", "Banana", "Orange"])
st.write(f"You chose: {fruit}")

# Slider
height = st.slider("Choose your height:", min_value=1.0, max_value=2.5, value=1.75)
st.write(f"Your height: {height} meters")

# Progress Bar
progress = st.progress(0)
for i in range(100):
    time.sleep(0.02)
    progress.progress(i + 1)
st.write("Progress complete!")

# Loading Indicator
with st.spinner("Loading..."):
    time.sleep(2)
st.success("Loading finished!")

# Visual feedback messages
st.success("Operation completed successfully!")
st.error("An error occurred!")
st.warning("Attention! Check your data.")
st.info("For more information, consult the documentation.")

# Balloons animation
if st.button("Show balloons"):
    st.balloons()

#ORGANIZAR E COLOCAR MAI ACESSórios 