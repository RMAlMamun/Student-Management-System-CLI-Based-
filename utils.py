def input_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Error: Input cannot be empty.")

def input_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Error: Roll number must be an integer.")
