from app.retriever import retrieve_documents 
from app.llm import generate_answer 


def answer_question(question):

    chunks = retrieve_documents(question)

    if not chunks:
        return{
            "answer":"I could'nt find relevant information in the stored documents.",
            "sources":[]

        } 

    context ="\n\n".join(
        f"""
        Source:{chunk.source} 
        Page:{chunk.page_number}
        Content:{chunk.content}
        """ 

        for chunk in chunks 
    ) 

    answer = generate_answer(question, context)

    sources = [
        {
            "source": chunk.source,
            "page": chunk.page_number
        } 

        for chunk in chunks 
    ] 

    return {
        "answer":answer,
        "sources":sources
    }
    