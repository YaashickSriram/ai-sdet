import json

class LLMResponse:
    def __init__(self, prompt : str, response : str, model : str):
        self.prompt = prompt
        self.response = response
        self.model = model
        self.wordcount = len(response.split())
    
    def is_empty(self) -> bool:
        return not self.response or self.response.isspace()
    
    def contains_uncertainty(self) -> bool:
        uncertainty_phrases = ["I don't know", "I cannot", "I'm not sure", "I am not sure"]
        for word in uncertainty_phrases:
            if word in self.response:
               return True
        return False
    
    def to_dict(self)-> dict:
         return self.__dict__.copy()
    
    def __repr__(self):
        return f"LLMResponse(model = {self.model}, words = {self.wordcount} )"

r1 = LLMResponse(
    prompt="What is the capital of France?",
    response="The capital of France is Paris.",
    model="llama3-8b"
)

r2 = LLMResponse(
    prompt="What is the meaning of life?", 
    response="I'm not sure, but many philosophers believe it's subjective.",
    model="llama3-8b"
)

# These should all print correct results:
print(r1.is_empty())              # False
print(r1.contains_uncertainty())  # False
print(r2.contains_uncertainty())  # True
print(r1.to_dict())               # {'prompt': ..., 'response': ..., 'model': ..., 'word_count': ...}
print(r1.__repr__)                         # LLMResponse(model=llama3-8b, words=6)

