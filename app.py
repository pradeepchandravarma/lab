import streamlit as st
from orchestrator import Orchestrator

st.set_page_config(page_title="Experiment Agent", layout="wide")
st.title("🧪 Experiment Chatbot (Grounded Mode)")

# ---- MySQL configuration ----
MYSQL_CFG = {
    "host": "localhost",
    "user": "root",
    "password": "123456789",
    "database": "lab",
}

@st.cache_resource
def get_orchestrator():
    return Orchestrator(MYSQL_CFG)

orch = get_orchestrator()

# ---- session state ----
if "messages" not in st.session_state:
    st.session_state.messages = []

if "last_plot" not in st.session_state:
    st.session_state.last_plot = None

def add_message(role, content):
    st.session_state.messages.append({"role": role, "content": content})

# ---- intent detection ----
def is_plot_request(text: str) -> bool:
    t = text.lower()
    return any(k in t for k in ["plot", "graph", "chart", "x vs y"])

def is_rag_request(text: str) -> bool:
    t = text.lower()
    return any(k in t for k in [
        "pdf", "paper", "document", "according to", "from the paper"
    ])

def is_insert_request(text: str) -> bool:
    t = text.lower()
    return any(k in t for k in [
        "{", "insert", "experiment", "x=", "y="
    ])

# ---- render chat history ----
st.subheader("Chat")

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"**You:** {msg['content']}")
    else:
        st.markdown(f"**Agent:** {msg['content']}")

st.markdown("---")

# ---- render persistent plot ----
if st.session_state.last_plot is not None:
    st.subheader("📈 x vs y Plot")
    st.pyplot(st.session_state.last_plot)

st.markdown("---")

# ---- user input ----
user_text = st.text_input(
    "Insert data, request a plot, or ask a question grounded in the PDFs"
)
send = st.button("Send")

# ---- handle input ----
if send and user_text:
    add_message("user", user_text)

    try:
        # ---- RAG ONLY ----
        if is_rag_request(user_text):
            answer = orch.run_rag(user_text)
            add_message("assistant", answer)

        # ---- Plot ----
        elif is_plot_request(user_text):
            fig, rows = orch.run_plot_all()
            st.session_state.last_plot = fig
            add_message(
                "assistant",
                f"Generated x vs y plot using {len(rows)} rows."
            )

        # ---- Insert ----
        elif is_insert_request(user_text):
            inserted = orch.run_insert(user_text)
            add_message(
                "assistant",
                f"Inserted into {inserted.table_name}: "
                f"id={inserted.experiment_id}, "
                f"date={inserted.experiment_date}, "
                f"x={inserted.x_value}, y={inserted.y_value}"
            )

        # ---- NOT GROUNDED → REFUSE ----
        else:
            add_message(
                "assistant",
                "I can only answer questions based on:\n"
                "- the experiment database, or\n"
                "- the uploaded PDF documents.\n\n"
                "Please rephrase your question to reference those sources."
            )

    except Exception as e:
        add_message("assistant", f"Error: {e}")

    st.experimental_rerun()
