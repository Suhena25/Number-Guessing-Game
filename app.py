
import streamlit as st
import random

st.set_page_config(
    page_title="Number Guessing Game",
    page_icon="🎮"
)

# Initialize game
if "secret_number" not in st.session_state:
    st.session_state.secret_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.won = False

st.title("🎮 Number Guessing Game")

st.write("Guess the secret number between 1 and 100!")

guess = st.number_input(
    "Enter your guess:",
    min_value=1,
    max_value=100,
    step=1
)

if st.button("Submit Guess"):
    if not st.session_state.won:
        st.session_state.attempts += 1

        if guess > st.session_state.secret_number:
            st.warning("Too High! Try again.")

        elif guess < st.session_state.secret_number:
            st.info("Too Low! Try again.")

        else:
            st.success("🎉 Congratulations! You guessed correctly!")
            st.session_state.won = True

if st.session_state.won:
    st.write("Total attempts:", st.session_state.attempts)

if st.button("🔄 New Game"):
    st.session_state.secret_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.won = False
    st.rerun()
