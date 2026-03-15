# PDF RAG - Document Q&A

Ask questions about your PDF documents using AI-powered Retrieval Augmented Generation (RAG).

## Setup

1. **Install dependencies** (if not already installed):

```bash
pip install -r requirements.txt
```

2. **Set your Google API key** (required for answer generation):

   - Get a free key at [Google AI Studio](https://aistudio.google.com/apikey)
   - Copy `.env.example` to `.env`
   - Add your key: `GOOGLE_API_KEY=your_key_here`

## Usage

1. Place your PDF(s) in this folder.
2. Run the RAG script:

```bash
python rag.py
```

3. Ask questions about your document. Examples:
   - "What is the company's revenue in 2023?"
   - "Summarize the main risks mentioned."
   - "What are the key financial metrics?"

## Commands

- **quit** / **exit** / **q** — Exit the program
- **rebuild** — Re-index all PDFs (use after adding new documents)

## How it works

1. **Indexing**: PDFs are loaded, split into chunks, and embedded using sentence-transformers.
2. **Storage**: Embeddings are stored in ChromaDB (in `chroma_db/`) for fast retrieval.
3. **Query**: Your question is embedded and matched to relevant chunks.
4. **Answer**: Google Gemini generates an answer from the retrieved context.

## Notes

- First run downloads the embedding model (~80MB) and builds the index.
- Later runs use the cached index; use `--rebuild` to re-index.
- Add more PDFs and run with `--rebuild` to include them.

## Sample PDF Source / Sumber PDF

- Sample PDF can be downloaded/view in this link: **https://raintbk.com/wp-content/uploads/2024/07/Annual-Report-PT-Resource-Alam-Indonesia-Tbk-tahun-2023.pdf**