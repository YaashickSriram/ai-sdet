# # EXERCISE 1: Error Handling
# # WHY: Test frameworks must never crash silently on bad input.
# # A test that errors out without a clear message is worse than no test.

# def safe_parse_response(response_text: str) -> dict:
#     """
#     Takes a string that should be valid JSON.
#     Returns parsed dict if valid.
#     Returns {"error": "invalid_json", "raw": response_text} if not.
#     Must never raise an exception — handle it internally.
#     """
#     import json
#     # YOUR CODE HERE
#     try:
#      parsed = json.loads(response_text)
#      return f"Valid JSON : {parsed}"
#     except json.JSONDecodeError:
#        return{
#           "error": "invalid_json", 
#               "raw": response_text
#               }

# # All four of these must run without crashing:
# print(safe_parse_response('{"name": "test", "score": 0.9}'))
# print(safe_parse_response("not json at all"))
# print(safe_parse_response(""))
# print(safe_parse_response('{"incomplete":'))


# # EXERCISE 2: *args and **kwargs
# # WHY: pytest fixtures, deepeval test configs, and logging utilities
# # all use this pattern heavily. You'll read this constantly.

# def log_test_result(test_name: str, *tags, **metadata):
#     """
#     Print format:
#     TEST: hallucination_check | tags: smoke, regression | model=llama3, score=0.9
#     """
#     # YOUR CODE HERE
#     print(f"TEST :{test_name} | tags: {tags} | model={metadata}" )

# log_test_result("hallucination_check", "smoke", "regression", model="llama3", score=0.9)
# log_test_result("schema_validation", "unit", threshold=0.8)


# EXERCISE 3: Working with a list of objects
# WHY: You'll build collections of LLMResponse objects in your test runner.
# Filtering, sorting, and reporting on them is bread-and-butter work.

# Import LLMResponse from day01_classes.py
# Create 4 LLMResponse objects — mix of uncertain and confident responses
# Filter out the uncertain ones
# Print the remaining using __repr__
# YOUR CODE HERE
from day_1_classes import LLMResponse

responses = [
   LLMResponse(
        "What is Python?",
        "Python is a programming language.",
        "llama3-A"
    ),
    LLMResponse(
        "Who invented time travel?",
        "I'm not sure.",
        "llama3-B"
    ),
    LLMResponse(
        "What is AI?",
        "AI stands for Artificial Intelligence.",
        "llama3-C"
    ),
    LLMResponse(
        "What happened before the Big Bang?",
        "I don't know.",
        "llama3-D"
    )
]

certain_responses = [
   response for response in responses if not response.contains_uncertainty()
]
print(certain_responses)

# EXERCISE 4: Sorting with lambda
# WHY: Ranking test results by score is something every eval dashboard does.

responses_data = [
    {"test": "hallucination", "score": 0.45},
    {"test": "relevance",     "score": 0.91},
    {"test": "toxicity",      "score": 0.12},
    {"test": "faithfulness",  "score": 0.78},
]
# Sort by score descending — one line using sorted() + lambda
# Print each item after sorting
# YOUR CODE HERE


# EXERCISE 5: String formatting for reports
# WHY: Your Month 2 projects generate test reports.
# The cleaner your output formatting, the more professional your portfolio looks.

# def format_test_summary(results: list[dict]) -> str:
#     """
#     Input:  [{"test": "hallucination", "score": 0.45}, ...]
    
#     Expected output:
#     ========== TEST SUMMARY ==========
#     hallucination    : 0.45  ❌ FAIL
#     relevance        : 0.91  ✅ PASS
#     toxicity         : 0.12  ❌ FAIL
#     faithfulness     : 0.78  ✅ PASS
#     ----------------------------------
#     Total: 4 | Passed: 2 | Failed: 2
#     ==================================
    
#     PASS threshold = 0.70
#     """
#     # YOUR CODE HERE
#     pass

# print(format_test_summary(responses_data))