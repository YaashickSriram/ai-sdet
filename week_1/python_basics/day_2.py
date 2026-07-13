# EXERCISE 1: Error Handling
# This is critical for test frameworks — tests must not crash on bad input

def safe_parse_response(response_text: str) -> dict:
    """
    Takes a string that should be valid JSON.
    Returns the parsed dict if valid.
    Returns {"error": "invalid_json", "raw": response_text} if not.
    Never raises an exception.
    """
    import json
    try :
        resp_ut = json.loads(response_text)
    except json.JSONDecodeError as error:
        return {"error" : "invalid_json", "raw" : response_text}
    return resp_ut
    

# Test cases — all must work without crashing:
print(safe_parse_response('{"name": "test", "score": 0.9}'))  # valid
print(safe_parse_response("not json at all"))                  # error dict
print(safe_parse_response(""))                                 # error dict
print(safe_parse_response('{"incomplete":'))                   # error dict


# EXERCISE 2: *args and **kwargs
# You'll see these everywhere in pytest and deepeval

def log_test_result(test_name: str, *tags, **metadata):
    """
    test_name: name of the test
    tags: any number of string tags e.g. "smoke", "regression"  
    metadata: any key=value pairs e.g. model="llama3", score=0.9
    
    Print like:
    TEST: hallucination_check | tags: smoke, regression | model=llama3, score=0.9
    """
    print(f"TEST: {test_name} | tags : {tags} | model = {metadata}")
    

log_test_result("hallucination_check", "smoke", "regression", model="llama3", score=0.9)
log_test_result("schema_validation", "unit", threshold=0.8)


# EXERCISE 3: List of Objects
# Create 3 LLMResponse objects (import your class from day01_classes.py)
# Filter out the ones that contain uncertainty
# Print the remaining ones using __repr__

# YOUR CODE HERE
from day_1_classes import LLMResponse, r1, r2

r3 = LLMResponse(prompt= "When is fifa worldcup 2026 starting", response= "Fifa 2026 is stating from June 11th", model="llama3-8b")

response_objects = [r1, r2, r3]
uncertainty_phrases = ["I don't know", "I cannot", "I'm not sure", "I am not sure"]


# EXERCISE 4: Sorting + Lambda
responses_data = [
    {"test": "hallucination", "score": 0.45},
    {"test": "relevance", "score": 0.91},
    {"test": "toxicity", "score": 0.12},
    {"test": "faithfulness", "score": 0.78},
]
# Sort by score descending — one line using sorted() + lambda
# YOUR CODE HERE
responses_data.sort(key=lambda x: x["score"], reverse= True)
print(responses_data)

# EXERCISE 5: String formatting for reports
# Given a test result dict, generate a formatted summary string

import json
def format_test_summary(results: list[dict]) -> str:
    """
    Input:  [{"test": "hallucination", "score": 0.45}, ...]
    Output: 
    ========== TEST SUMMARY ==========
    hallucination    : 0.45  ❌ FAIL
    relevance        : 0.91  ✅ PASS
    toxicity         : 0.12  ❌ FAIL
    faithfulness     : 0.78  ✅ PASS
    ----------------------------------
    Total: 4 | Passed: 2 | Failed: 2
    ==================================
    
    PASS threshold = 0.7
    """
    # YOUR CODE HERE

    lines = ["========== TEST SUMMARY =========="]
    threshold_score = 0.7
    test_passed = 0
    test_failed = 0
    total_test = 0

    print(lines)
    for result in results:
        test_score = result["score"]
        test_type = result["test"]

        if test_score >= threshold_score:
             test_status = "PASS"
             test_passed += 1
        if test_score <= threshold_score:
             test_status = "FAIL"
             test_failed += 1
        
        lines.append(f"{test_type:<15} : {test_score:2f} | {test_status}")

    
    total_test = test_passed + test_failed

    
    lines.append("----------------------------------")
    lines.append(f"Total : {total_test} | Passed : {test_passed} | Failed : {test_failed}")

    return "\n".join(lines)

print(format_test_summary(responses_data))