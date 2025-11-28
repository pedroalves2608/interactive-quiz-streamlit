import streamlit as st

st.title('Interactive General Knowledge Quiz')
st.write('Test your knowledge!')

# List of questions
questions = [
    {
        "question": "What is the capital of France?",
        "options": ["London", "Berlin", "Paris", "Rome"],
        "answer": "Paris"
    },
    {
        "question": "Who wrote 'Hamlet'?",
        "options": ["Charles Dickens", "William Shakespeare", "Mark Twain", "Leo Tolstoy"],
        "answer": "William Shakespeare"
    },
    {
        "question": "Which chemical element is represented by the symbol 'O'?",
        "options": ["Gold", "Oxygen", "Silver", "Iron"],
        "answer": "Oxygen"
    },
]

# Initialize session_state
if 'answers' not in st.session_state:
    st.session_state['answers'] = {}

# Display questions inside expanders
for idx, item in enumerate(questions):
    with st.expander(f"Question {idx + 1}"):
        st.write(item["question"])
        
        user_answer = st.radio(
            "Choose an option:",
            item["options"],
            key=f"question_{idx}"
        )

        # Save in session_state
        st.session_state['answers'][f"question_{idx}"] = user_answer

# Button to check results
if st.button("Check answers"):
    correct = 0

    for idx, item in enumerate(questions):
        correct_answer = item["answer"]
        user_answer = st.session_state['answers'].get(f"question_{idx}")

        if user_answer == correct_answer:
            correct += 1

    st.success(f"You got {correct} out of {len(questions)} questions right!")

#ORGANIZAR E COLOCAR MAI ACESSórios 