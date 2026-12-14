# Types of errors in Python

# 1. Syntax error
# Breaks the rules of the language, so the program does not run.
# The faulty code is kept in a string so this file can still run.
code = "print('Hello'"
try:
    compile(code, "<string>", "exec")
except SyntaxError as e:
    print("Syntax error:", e.msg)

# 2. Logic error
# The program runs without any error but the answer is wrong.
marks = [80, 90, 70]
wrong = sum(marks) / 2
correct = sum(marks) / len(marks)
print("Logic error: wrong average =", wrong, ", correct average =", correct)

# 3. Runtime error (exception)
# The error happens while the program is running.
try:
    print(10 / 0)
except ZeroDivisionError as e:
    print("Runtime error:", e)
