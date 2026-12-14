from pydantic import BaseModel 

class QuestionRequest(BaseModel):
    question : str 

class Source(BaseModel):
    source : str 
    page : int 

class AnswerQuestion(BaseModel):
    answer : str 
    sources : list[Source] 