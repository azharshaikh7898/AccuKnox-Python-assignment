# Assignment 2 -- AI and Large Language Models

**Candidate:** Mohd Azhar Shaikh\
**Assignment:** AccuKnox AI Security Engineer -- Assignment 2

This folder contains written responses covering AI/ML/Deep Learning/LLM
proficiency, the architecture of an LLM-powered chatbot, and research
into vector databases.

------------------------------------------------------------------------

## Question 1: Rate your proficiency in AI, ML, Deep Learning, and LLMs

  Domain             Proficiency
  ------------------ -------------
  LLM                A
  Deep Learning      B
  AI                 A
  Machine Learning   B

### Explanation

My strongest practical experience is in building LLM-powered
applications, integrating AI APIs, developing RAG pipelines, and
implementing multi-agent workflows.

I have a working understanding of machine learning and deep learning
fundamentals and am continuing to strengthen my practical implementation
skills.

------------------------------------------------------------------------

## Question 2: Explain the architecture of an LLM-powered chatbot

An LLM-powered chatbot typically consists of the following components:

1.  **Frontend:** A React or Next.js interface where users interact with
    the chatbot.
2.  **Backend/API:** A FastAPI or Flask backend that receives user
    messages, validates requests, and communicates with the LLM.
3.  **LLM:** A model such as GPT, Claude, or Gemini that generates
    responses.
4.  **Prompt Engineering:** Instructions and context that guide the
    model's responses.
5.  **Conversation Memory:** Maintains previous messages to provide
    conversational context.
6.  **Database:** PostgreSQL can store users, conversations, and chat
    history.
7.  **RAG and Vector Database:** Retrieves relevant information from
    external documents using embeddings and similarity search.
8.  **Response Generation:** The backend returns the generated response
    to the frontend.

### High-level implementation approach

I would build the backend using FastAPI and connect it to an LLM API.
When a user sends a message, the backend receives it, validates the
request, and maintains the conversation history.

For knowledge-based questions, I would implement a Retrieval-Augmented
Generation (RAG) pipeline. Documents would be divided into smaller
chunks, converted into embeddings, and stored in a vector database. When
a user asks a question, the system retrieves relevant information and
includes it in the prompt sent to the LLM.

The generated response would then be returned to the frontend, while
conversation details could be stored in PostgreSQL.

I would also include authentication, input validation, error handling,
logging, and rate limiting to make the application more reliable and
secure.

------------------------------------------------------------------------

## Question 3: Research vector databases and explain which one you would choose

A vector database stores and searches numerical representations of
information called **embeddings**. These embeddings capture the semantic
meaning of text, images, or other data.

Unlike traditional keyword search, vector databases can find information
based on meaning.

For example, a search for "How can I reset my password?" could retrieve
a document titled "Steps to recover your account" even if the wording is
different.

### How a vector database works

1.  Collect documents and divide them into smaller chunks.
2.  Use an embedding model to convert each chunk into a numerical
    vector.
3.  Store the vectors along with the original content and metadata.
4.  Convert the user's query into an embedding.
5.  Perform similarity search to retrieve relevant chunks.
6.  Pass the retrieved context to the LLM to generate an answer.

### Use case

I would use a vector database to build an internal company knowledge
chatbot that can answer questions using company documentation, technical
guides, and internal policies.

### My choice: ChromaDB

I would choose ChromaDB because:

-   It integrates easily with Python.
-   It supports vector similarity search.
-   It is straightforward to set up and use.
-   It works well for prototyping and small-to-medium RAG applications.
-   It supports local development.

For larger production workloads, I would also evaluate Qdrant based on
scalability, filtering requirements, deployment options, and operational
needs.

### Conclusion

Vector databases help LLM applications retrieve relevant external
knowledge based on semantic meaning, allowing them to generate more
context-aware and useful responses.

------------------------------------------------------------------------

## Folder structure

``` text
Assignment-2-AI-LLM/
└── README.md
```

## Notes

-   This folder contains the written answers for Assignment 2.
-   These responses describe concepts and a proposed implementation
    approach; they do not represent a runnable chatbot application.
-   No API keys or credentials are required to read this document.
