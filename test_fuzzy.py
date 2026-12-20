from fuzzy_system import (
    calculate_waiting_time,
    get_recommendation
)

# Test Case 1
queue = 5
speed = 9

result = calculate_waiting_time(queue, speed)
category, advice = get_recommendation(result)

print("\n----- CANTEEN QUEUE ADVISOR -----")
print("Queue Length:", queue, "students")
print("Service Speed:", speed, "/10")
print("Estimated Waiting Time:", round(result, 2), "minutes")
print("Waiting Category:", category)
print("Recommendation:", advice)


# Test Case 2
queue = 40
speed = 2

result = calculate_waiting_time(queue, speed)
category, advice = get_recommendation(result)

print("\n----- SECOND TEST CASE -----")
print("Queue Length:", queue, "students")
print("Service Speed:", speed, "/10")
print("Estimated Waiting Time:", round(result, 2), "minutes")
print("Waiting Category:", category)
print("Recommendation:", advice)