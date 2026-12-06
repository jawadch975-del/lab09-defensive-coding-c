user_input = input("Enter a calculation: ")

try:
    result = eval(user_input)
    print("Result:", result)
except Exception as e:
    print("Error:", e)