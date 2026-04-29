import streamlit as st
import os
from dotenv import load_dotenv

from youtube_transcript_api import YouTubeTranscriptApi
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

# Load API key
load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

# UI
st.set_page_config(page_title="YouTube RAG App")
st.title("🎥 YouTube Video Q&A (RAG)")

video_id = st.text_input("Enter YouTube Video ID:")
question = st.text_input("Ask a question:")

if st.button("Get Answer"):

    with st.spinner("Processing..."):

        # Step 1: Transcript
        ytt_api = YouTubeTranscriptApi()
        transcript_list = ytt_api.fetch(video_id)

        transcript = ""
        for t in transcript_list:
            transcript += t.text + " "

        # Step 2: Split
        splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        chunks = splitter.create_documents([transcript])

        # Step 3: Embeddings
        embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

        vector_store = FAISS.from_documents(chunks, embeddings)
        retriever = vector_store.as_retriever(search_kwargs={"k": 4})

        # Step 4: Gemini LLM
        llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0.2
        )

        # Step 5: Prompt
        prompt = PromptTemplate(
            input_variables=["context", "question"],
            template="""
Answer ONLY from the context below.
If not found, say "I don't know".

Context:
{context}

Question:
{question}
"""
        )

        # Step 6: Chain
        def format_docs(docs):
            text = ""
            for doc in docs:
                text += doc.page_content + "\n\n"
            return text

        chain = RunnableParallel({
            "context": retriever | RunnableLambda(format_docs),
            "question": RunnablePassthrough()
        }) | prompt | llm | StrOutputParser()

        # Step 7: Get Answer
        answer = chain.invoke(question)

        st.subheader("Answer:")
        st.write(answer)