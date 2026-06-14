import os
import streamlit as st
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_mistralai import ChatMistralAI
from langchain_community.vectorstores import FAISS

#embedding
from langchain_community.embeddings import HuggingFaceBgeEmbeddings
#q and chain
from langchain.chains import RetrievalQA


#load env file
load_dotenv()

st.set_page_config(page_title="DocMindAI",layout="wide")
st.title("DocMindAI-chat with your Documents(Mistral)")

#api loading
api_key=os.getenv("MISTRAL_API_KEY")
if not api_key:
    st.error("MISTRAL_API_KEY not found in .env file ")
    st.stop()

uploaded_file=st.file_uploader("Upload a PDF file ",type='pdf')

vectorstore_path="vectorstore"

if uploaded_file:
    os.makedirs("data",exist_ok=True)
    file_path=f"data/{uploaded_file.name}"

    with open(file_path,"wb") as f:
        f.write(uploaded_file.read())
    st.success("File uploaded Sucessfully!")

    #load pdf
    loader=PyPDFLoader(file_path)
    pages=loader.load()

    #text split
    splitter=RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    docs=splitter.split_documents(pages)


    #embedding   
    embeddings=HuggingFaceBgeEmbeddings(
        model_name="BAAI/bge-small-en-v1.5"
    )
    vectorstore=FAISS.from_documents(docs,embeddings)

    vectorstore.save_local(vectorstore_path)
    st.success("Document processed and stored in vector database ")

st.subheader("Ask question your Document.. ")

query=st.text_input("Enter your question..")

if query:
    if not os.path.exists(vectorstore_path):
        st.warning("Please upload PDF First")
        st.stop()

    embeddings=HuggingFaceBgeEmbeddings(
        model_name="BAAI/bge-small-en-v1.5"
    )
    vectorstore=FAISS.load_local(
        vectorstore_path,
        embeddings,
        allow_dangerous_deserialization=True
    )
    retriever=vectorstore.as_retriever()

    llm=ChatMistralAI(
        api_key=api_key,
        model="mistral-large-latest"
    )
    qa=RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever
    )
    response=qa.run(query)

    st.write("Answer")
    st.write(response)