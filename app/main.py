from app.document_loader import load_document 
from app.chunker import split_text 
from app.embeddings import generate_embeddings 
from app.storage import store_chunks 
from fastapi import FastAPI 
from app.rag import answer_question
from app.schema import AnswerQuestion, QuestionRequest, Source

#load documents 

documents = load_document() 

#split documents into chunks 

chunks = split_text(documents) 

#generate embeddings 

vectors = generate_embeddings(chunks)

#store embeddings and chunks in PostgreSQL 

store_chunks(chunks, vectors) 

print("Document processing completed") 

app = FastAPI(title="Document-Research-Assistant") 

@app.get("/get")

def start_app():

    return {"message":"app running sucessfully"}       

@app.post("/post", response_model=AnswerQuestion)
def ask_question_endpoint(request: QuestionRequest):
    result = answer_question(request.question)

    return result

