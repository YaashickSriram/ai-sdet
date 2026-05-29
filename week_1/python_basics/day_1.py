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
phrases_with_more_than_50_chars = []
for response in responses:
     if len(response) > 50:
          phrases_with_more_than_50_chars.append(response)
print(phrases_with_more_than_50_chars)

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
failed_tests = []
for key,val in test_results.items():
     if val == 'fail':
          failed_tests.append(key)
print(failed_tests)

# EXERCISE 3: Functions
# Write a function that takes a string and returns True if it contains 
# any of these words: ["I don't know", "I cannot", "I'm not sure"]
def is_uncertain_response(text: str) -> bool:
    # YOUR CODE HERE
    uncertain_phrases = ["I don't know", "I cannot", "I'm not sure"]
    for phrase in uncertain_phrases:
         if phrase in text:
              return True
         return False


# Test it:
print(is_uncertain_response("I don't know the answer"))  # True
print(is_uncertain_response("I cannot answer this"))  # True
print(is_uncertain_response("The answer is 42"))          # False


# # EXERCISE 4: List Comprehension
# # From the responses list above, create a new list of their character lengths
# # Do it in ONE line
# # YOUR CODE HERE
print([len(phrase) for phrase in responses])


# EXERCISE 5: File I/O
 # Write the test_results dict to a file called "results.json", then read it back
import json
# YOUR CODE HERE

with open("results.json", 'w') as file:
     json.dump(test_results, file)
     print("Data stored as json in path results.json")
with open("resuls.json", "r") as file:
    loaded = json.loads(file)
    print(loaded)