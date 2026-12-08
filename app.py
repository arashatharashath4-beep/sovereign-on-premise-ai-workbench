import streamlit as st
from modules.llm_engine import ask_ai
from modules.rag_engine import build_knowledge_base, search_knowledge_base
from modules.vision_engine import analyze_image

st.set_page_config(
    page_title="Sovereign On-Premise AI Workbench",
    page_icon="🛡️",
    layout="wide"
)

# Sidebar - System Status & Security Info
with st.sidebar:
    st.title("🛡️ Sovereign AI")
    st.success("🟢 Status: 100% Air-Gapped / Offline")
    st.markdown("---")
    st.markdown("**Active Local Models:**")
    st.code("LLM: qwen3.5:4b\nVision: qwen3-vl:4b\nEmbed: nomic-embed-text")
    st.markdown("---")
    st.caption("Zero external cloud calls. All data stays strictly on this machine.")

# Main Header
st.title("Sovereign On-Premise Agentic AI Workbench")
st.caption("SIH 2026 PS 26117 • Enterprise Air-Gapped Intelligence System")

# 3 Main Tabs
tab1, tab2, tab3 = st.tabs([
    "💬 Offline AI Chat & Code",
    "📄 Document RAG (PDF / TXT)",
    "🖼️ Vision & Diagram Analyzer"
])

# --- TAB 1: CHAT & CODE HELPER ---
with tab1:
    mode = st.radio(
        "Select Agent Mode:",
        ["General Chat", "Code & Script Helper"],
        horizontal=True
    )

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if user_prompt := st.chat_input("Ask anything offline..."):
        st.session_state.messages.append({"role": "user", "content": user_prompt})
        with st.chat_message("user"):
            st.markdown(user_prompt)

        with st.chat_message("assistant"):
            with st.spinner("Local AI thinking..."):
                reply = ask_ai(user_prompt, mode=mode)
                st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})

# --- TAB 2: OFFLINE DOCUMENT RAG ---
with tab2:
    st.subheader("Ask Questions from Confidential Local Documents")
    uploaded_doc = st.file_uploader("Upload PDF or TXT file", type=["pdf", "txt"])

    if uploaded_doc is not None:
        if "kb_name" not in st.session_state or st.session_state.kb_name != uploaded_doc.name:
            with st.spinner("Indexing document locally using nomic-embed-text..."):
                st.session_state.kb = build_knowledge_base(uploaded_doc)
                st.session_state.kb_name = uploaded_doc.name
            st.success(f"Indexed {len(st.session_state.kb)} chunks locally!")

        doc_query = st.text_input("Enter your question about this document:")
        if st.button("Search & Answer") and doc_query:
            with st.spinner("Searching local knowledge base..."):
                relevant_chunks = search_knowledge_base(doc_query, st.session_state.kb)
                context = "\n\n".join(relevant_chunks)
                rag_prompt = (
                    f"Answer the question strictly using ONLY the context below.\n\n"
                    f"Context:\n{context}\n\n"
                    f"Question: {doc_query}"
                )
                answer = ask_ai(rag_prompt, mode="General Chat")
                st.markdown("### Answer:")
                st.write(answer)
                with st.expander("View Retrieved Source Chunks"):
                    for i, c in enumerate(relevant_chunks, 1):
                        st.markdown(f"**Chunk {i}:** {c}")

# --- TAB 3: OFFLINE VISION ANALYZER ---
with tab3:
    st.subheader("Offline Image, Chart & Technical Diagram Analysis")
    uploaded_img = st.file_uploader("Upload an image (PNG, JPG, JPEG)", type=["png", "jpg", "jpeg"])

    if uploaded_img is not None:
        st.image(uploaded_img, caption="Uploaded Image", width=400)
        img_question = st.text_input(
            "What do you want to know about this image?",
            value="Explain this image or diagram in detail."
        )
        if st.button("Analyze Image Offline"):
            with st.spinner("Analyzing image with qwen3-vl:4b..."):
                img_bytes = uploaded_img.getvalue()
                vision_reply = analyze_image(img_bytes, img_question)
                st.markdown("### Vision Analysis:")
                st.write(vision_reply)