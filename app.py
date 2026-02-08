import streamlit as st
from orchestrator import Orchestrator

st.set_page_config(page_title="Experiment Agent", layout="wide")
st.title("🧪 Experiment Chatbot (Grounded Mode)")



@st.cache_resource
def get_orchestrator():
    return Orchestrator()

orch = get_orchestrator()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "last_plot" not in st.session_state:
    st.session_state.last_plot = None

def add(role, content):
    st.session_state.messages.append({"role": role, "content": content})

def is_plot(t): return any(k in t.lower() for k in ["plot", "graph", "chart"])
def is_rag(t):
    t = t.lower()
    keywords = [
        "pdf",
        "document",
        "paper",
        "according to",
        "sop",
        "procedure",
        "standard operating procedure",
        "policy",
        "guideline",
        "manual"
    ]
    return any(k in t for k in keywords)

def is_insert(t): return "{" in t

st.subheader("Chat")
for m in st.session_state.messages:
    st.markdown(f"**{m['role'].capitalize()}:** {m['content']}")

st.markdown("---")

if st.session_state.last_plot is not None:
    st.pyplot(st.session_state.last_plot)

user_text = st.text_input("Insert data, plot, or ask from documents")
if st.button("Send") and user_text:
    add("user", user_text)

    try:
        if is_rag(user_text):
            add("assistant", orch.run_rag(user_text))
        elif is_plot(user_text):
            fig, rows = orch.run_plot_all()
            st.session_state.last_plot = fig
            add("assistant", f"Plotted {len(rows)} rows.")
        elif is_insert(user_text):
            p = orch.run_insert(user_text)
            add("assistant", f"Inserted into {p.table_name} (id={p.experiment_id})")
        else:
            add("assistant", "I only answer from DB or PDFs.")
    except Exception as e:
        add("assistant", f"Error: {e}")

    st.experimental_rerun()
