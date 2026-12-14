
from app.rag import answer_question

question = "What benefits are available to employees?"

result = answer_question(question)

print(result["answer"])

print("\nSources:")

for source in result["sources"]:
    print(f"{source['source']} - Page {source['page']}")
