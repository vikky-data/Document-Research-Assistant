from sqlalchemy.orm import sessionmaker 
from app.models import DocumentChunk 
from app.embeddings import create_embeddings 
from app.database import engine 
from app.document_loader import load_document 
from app.chunker import split_text 

SessionLocal = sessionmaker(bind=engine)  
#documents = load_document()
#chunks = split_text(documents) 

def retrieve_documents(question, k=5):

    embeddings = create_embeddings()

    question_vector = embeddings.embed_query(question)

    with SessionLocal() as session:

        results = (
            session.query(DocumentChunk)
            .order_by(
                DocumentChunk.embedding.cosine_distance(question_vector)
            )
            .limit(k)
            .all()
        )

    return results 

