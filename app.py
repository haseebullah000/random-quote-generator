import streamlit as st
import random

# List of sample quotes
QUOTES = [
    "The best way to get started is to quit talking and begin doing. – Walt Disney",
    "Don't let yesterday take up too much of today. – Will Rogers",
    "It's not whether you get knocked down, it's whether you get up. – Vince Lombardi",
    "If you are working on something exciting, it will keep you motivated. – Steve Jobs",
    "Success is not in what you have, but who you are. – Bo Bennett",
    "Your time is limited, so don't waste it living someone else's life. – Steve Jobs",
    "The harder you work for something, the greater you’ll feel when you achieve it. – Unknown",
    "Dream bigger. Do bigger. – Unknown",
    "Don’t watch the clock; do what it does. Keep going. – Sam Levenson",
    "Great things never come from comfort zones. – Unknown"
]

# Streamlit app
st.title("Random Quote Generator")

st.write("Click the button below to get a random inspirational quote!")

if st.button("Get Quote"):
    quote = random.choice(QUOTES)
    st.success(quote)
