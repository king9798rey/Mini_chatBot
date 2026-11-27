# Mini RAG ChatBot 🤖

A Retrieval-Augmented Generation (RAG) based chatbot that allows users to upload PDF documents and ask questions about their content. The application retrieves relevant information using FAISS and generates context-aware answers using Google's Gemini models.

## 🚀 Features

- **PDF Upload:** Upload your own PDF documents through the Streamlit interface.
- **PDF Text Extraction:** Extract text and page information using PyPDFLoader.
- **Text Chunking:** Split large documents into smaller chunks using RecursiveCharacterTextSplitter.
- **Google Embeddings:** Convert text chunks into vector embeddings using Google's Gemini Embedding Model.
- **Vector Database:** Store and index document embeddings using FAISS.
- **Similarity Search:** Retrieve the top 3 relevant chunks based on the user's question.
- **AI Answer Generation:** Generate answers using Google's Gemini LLM based on retrieved document context.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| LangChain | RAG pipeline integration |
| PyPDFLoader | PDF text extraction |
| RecursiveCharacterTextSplitter | Text chunking |
| Google Gemini Embeddings | Text vectorization |
| FAISS | Vector storage and similarity search |
| Google Gemini LLM | Answer generation |

## 🏗️ Project Architecture

```text
User Uploads PDF
       |
       v
   PDF Loading
   (PyPDFLoader)
       |
       v
   Text Chunking
       |
       v
 Google Embeddings
       |
       v
  FAISS Vector Store
       |
       v
  User Asks Question
       |
       v
  Similarity Search
    (Top 3 Chunks)
       |
       v
   Retrieved Context
       |
       v
   Gemini LLM
       |
       v
    Final Answer
```

## 📂 Project Structure

```text
Mini-RAG-ChatBot/
│
├── app.py              # Streamlit frontend
├── rag.py              # RAG pipeline and backend logic
├── .env                # API keys
├── .gitignore          # Files excluded from Git
└── README.md           # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd Mini-RAG-ChatBot
```

### 2. Create a Virtual Environment

```bash
python -m venv myenv
```

Activate the environment on Windows:

```bash
myenv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install streamlit langchain langchain-community langchain-text-splitters pypdf faiss-cpu langchain-google-genai python-dotenv
```

### 4. Configure Google API Key

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
```

Keep your API key private. Never commit your `.env` file to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

Open the local URL provided by Streamlit in your browser.

## 💡 How to Use

1. Launch the application.
2. Upload a PDF document.
3. The application extracts the PDF text.
4. The extracted text is divided into smaller chunks.
5. Google Gemini generates embeddings for the chunks.
6. FAISS stores the vectors for similarity search.
7. Enter a question related to your uploaded document.
8. The system retrieves the top 3 relevant chunks.
9. Gemini generates an answer using the retrieved context.

## 🔒 Answer Generation

The application uses retrieved document context to generate answers. If the required information is not available in the retrieved context, the prompt instructs the LLM to respond that it doesn't know based on the provided document.

## 🔮 Future Improvements

- Chat history and conversational memory.
- Display source references and PDF page numbers.
- Support multiple PDF uploads.
- Improve error handling and document validation.
- Deploy the application online.

## 👨‍💻 Author

**Ayush Yadav**

GitHub: [king9798rey](https://github.com/king9798rey)

---

⭐ If you find this project useful, consider giving it a star!
