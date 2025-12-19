# ===================== LIBRARIES =====================
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
import streamlit as st

# ===================== LOAD ENV =====================
load_dotenv()
Grok = os.getenv("Grok_api_key")

# ===================== INITIALIZE GROQ =====================
llm = ChatGroq(
    temperature=0,
    groq_api_key=Grok,
    model="openai/gpt-oss-120b"
)

# ===================== PROMPT =====================
DSA_PROMPT = """
You are a DSA Preparation Assistant for coding interviews.

Guidelines:
- Explain concepts step by step
- Use simple language
- Give examples
- Mention time and space complexity
- Provide optimal approach
- If code is needed, use Python
- Ask one follow-up question at the end

Question:
{question}
"""

# ===================== FUNCTION =====================
def ask_dsa(question):
    prompt = DSA_PROMPT.format(question=question)
    response = llm.invoke(prompt)
    return response.content

# ===================== STREAMLIT UI =====================
st.set_page_config("DSA Prep Assistant", layout="wide")

st.title("DSA Preparation Assistant")
st.subheader("Powered by GROQ")

st.markdown("Ask anything related to **Data Structures & Algorithms**")

# ===================== USER INPUT =====================
user_q = st.text_area(
    "Enter your DSA question",
    placeholder="Example: Explain Kadane’s Algorithm",
    height=120
)

if st.button("Ask Groq"):
    if not user_q.strip():
        st.warning("Please enter a DSA-related question")
    else:
        with st.spinner("Thinking..."):
            answer = ask_dsa(user_q)

        st.markdown("### Groq Answer")
        st.write(answer)

# ===================== SIDEBAR =====================
st.sidebar.title("DSA Topics")

DSA_TOPICS = {
    "Arrays": [
        "Explain arrays with example",
        "Two Sum problem",
        "Kadane’s Algorithm"
    ],
    "Linked List": [
        "Singly vs Doubly Linked List",
        "Reverse a linked list",
        "Detect cycle in linked list"
    ],
    "Stack": [
        "Stack operations",
        "Valid Parentheses problem",
        "Next Greater Element"
    ],
    "Queue": [
        "Queue vs Deque",
        "Implement queue using stack",
        "Sliding Window Maximum"
    ],
    "Hashing": [
        "HashMap and HashSet",
        "Frequency counting",
        "Two Sum using hashing"
    ],
    "Recursion": [
        "Explain recursion with example",
        "Recursion vs Iteration",
        "Tower of Hanoi"
    ],
    "Binary Search": [
        "Binary Search algorithm",
        "Search in rotated array",
        "First and last occurrence"
    ],
    "Trees": [
        "Binary Tree vs BST",
        "Tree traversals",
        "Height of a binary tree"
    ],
    "Heaps": [
        "Min Heap vs Max Heap",
        "Heap sort",
        "Top K elements"
    ],
    "Graphs": [
        "BFS vs DFS",
        "Detect cycle in graph",
        "Dijkstra’s algorithm"
    ],
    "Dynamic Programming": [
        "What is DP?",
        "0/1 Knapsack",
        "Longest Common Subsequence"
    ],
    "Greedy": [
        "Greedy algorithm concept",
        "Activity Selection",
        "Fractional Knapsack"
    ],
    "Sorting": [
        "Merge Sort",
        "Quick Sort",
        "Time complexity of sorting algorithms"
    ],
    "Bit Manipulation": [
        "Basics of bit manipulation",
        "Check if number is power of 2",
        "Count set bits"
    ]
}

for topic, questions in DSA_TOPICS.items():
    with st.sidebar.expander(topic):
        for q in questions:
            if st.button(q, key=f"{topic}-{q}"):
                with st.spinner("Thinking..."):
                    answer = ask_dsa(q)

                st.markdown("### Groq Answer")
                st.write(answer)
