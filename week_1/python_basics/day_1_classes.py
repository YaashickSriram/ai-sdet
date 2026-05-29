class LLMResponse:
    def __init__(self, prompt : str, response : str, model : str):
        self.prompt = prompt
        self.response = response
        self.model = model
        self.word_count = len(response.split())
    
    def is_empty(self) -> bool:
        if self.response.strip() == '':
            return True
        else:
            return False
    
    def contains_uncertainty(self) -> bool:
        uncertain_phrases = ["I don't know", "I cannot", "I'm not sure", "I am not sure"]
        for words in uncertain_phrases:
            if words in self.response:
                return True
        return False
    
    def to_dict(self):
        return{
            'prompt': self.prompt,
            'response': self.response,
            'model' :self.model,
            'word_count' : self.word_count
                            }
    
    def __repr__(self):
        return f"LLMResponse({self.model}, words = {self.word_count})"
    
#Tests

res1 = LLMResponse(prompt="What is the capital of france", response="    string ", model="llama3-8b")
res2 = LLMResponse(prompt="What is the meaning of life?", 
    response="I'm not sure, but many philosophers believe it's subjective.",
    model="llama3-8b")

print(res1.is_empty())
print(res2.contains_uncertainty())
print(res2.to_dict())
print(res1.to_dict())
print(res1.__repr__())
