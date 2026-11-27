import streamlit as st
from rag import process_pdf, create_vector_store, retrieve_documents, generate_answer

st.title("Mini RAG ChatBot")

#PDF Upload
uploaded_file = st.file_uploader(
    "Upload PDF here",
    type=["pdf"]
)

if uploaded_file is not None:

    if st.session_state.get("file_name") != uploaded_file.name:

    #Process PDF
        chunks, total_pages = process_pdf(uploaded_file)
        vector_store = create_vector_store(chunks)

        st.success("PDF Uploaded Successfully!")

        st.session_state.vector_store = vector_store
        st.session_state.file_name = uploaded_file.name
        st.write("Total Pages:", total_pages)
        st.write("Total Chunks:", len(chunks))
        st.write("FAISS Vector Store Created!")
    st.success("PDF Processed Successfully!")

#Question
question = st.chat_input("Write Your Questions Here")

if question:

        retrieved_docs = retrieve_documents(
            st.session_state.vector_store,
            question
        )
        answer = generate_answer(question, retrieved_docs)

        st.subheader("Answer")
        st.write(answer)

        st.write("Relevant documents retrieved successfully!")