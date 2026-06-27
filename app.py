import streamlit as st
from rag_engine import get_query_engine

st.set_page_config(page_title="CybSec RAG", page_icon="🛡️", layout="wide")
st.title("🛡️ Personal Cybersecurity Knowledge Base")
st.caption("Ask anything — answers come directly from your notes.")

@st.cache_resource
def load_engine():
    return get_query_engine()

engine = load_engine()

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if prompt := st.chat_input("Ask about your cybersecurity notes..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching your notes..."):
            response = engine.query(prompt)
            answer = str(response)
            
            # Show source references
            sources = []
            if hasattr(response, 'source_nodes'):
                for node in response.source_nodes:
                    fname = node.metadata.get('file_name', 'Unknown')
                    if fname not in sources:
                        sources.append(fname)

            st.write(answer)
            if sources:
                st.caption(f"📄 Sources: {', '.join(sources)}")

    st.session_state.messages.append({"role": "assistant", "content": answer})