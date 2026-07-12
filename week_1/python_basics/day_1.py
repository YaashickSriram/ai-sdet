# EXERCISE 1: Lists + Loops
# Given a list of LLM responses, print only the ones longer than 50 chars
responses = [
    "Yes", 
    "The capital of France is Paris, which is located in northern France.",
    "No",
    "RAG stands for Retrieval Augmented Generation, a technique used in AI systems.",
    "OK"
]
# YOUR CODE HERE
[print(response) for response in responses if len(response)>=50]

# EXERCISE 2: Dictionaries
# Create a dict of test_name → result (pass/fail), then print only failed tests
test_results = {
    "hallucination_check": "pass",
    "schema_validation": "fail", 
    "response_length": "pass",
    "toxicity_check": "fail",
    "relevance_score": "pass"
}
# YOUR CODE HERE
[print(key) for key,value in test_results.items() if value == "fail"]

# EXERCISE 3: Functions
# Write a function that takes a string and returns True if it contains 
# any of these words: ["I don't know", "I cannot", "I'm not sure"]
def is_uncertain_response(text: str) -> bool:
    # YOUR CODE HERE
    uncertain_words = ["I don't know", "I cannot", "I'm not sure"]
    for word in uncertain_words:
        if word in text:
            return True
        return False
# Test it:
print(is_uncertain_response("I don't know the answer"))  # True
print(is_uncertain_response("The answer is 42"))          # False


# EXERCISE 4: List Comprehension
# From the responses list above, create a new list of their character lengths
# Do it in ONE line
[print(len(response)) for response in responses]
# YOUR CODE HERE


# EXERCISE 5: File I/O
# Write the test_results dict to a file called "results.json", then read it back
import json
import os

with open("results.json", "w") as file:
    json.dump(test_results, file, indent=4)
print("results.json created successfully")

with open("results.json", "r") as file:
   json_file =  json.load(file)
print(f'JSON file : {json_file}')
# YOUR CODE HERE