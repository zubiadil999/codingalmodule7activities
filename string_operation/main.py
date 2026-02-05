# Python String Operations
# Simple and beginner-friendly examples

print("📘 String Operations in Python\n")

# 1️⃣ Creating Strings
name = "Codingal"
message = 'Hello Students'

print("Name:", name)
print("Message:", message)

print("\n---------------------")

# 2️⃣ String Concatenation (Joining strings)
first = "Hello"
second = "World"

print("Concatenation:", first + " " + second)

print("\n---------------------")

# 3️⃣ String Repetition
print("Repetition:", "Hi! " * 3)

print("\n---------------------")

# 4️⃣ String Length
text = "Python"
print("Length of text:", len(text))

print("\n---------------------")

# 5️⃣ Accessing Characters (Indexing)
word = "Coding"
print("First character:", word[0])
print("Last character:", word[-1])

print("\n---------------------")

# 6️⃣ String Slicing
print("Slicing (0 to 4):", word[0:4])
print("Slicing (2 to end):", word[2:])

print("\n---------------------")

# 7️⃣ Changing Case
sentence = "welcome to python"

print("Uppercase:", sentence.upper())
print("Lowercase:", sentence.lower())
print("Title Case:", sentence.title())

print("\n---------------------")

# 8️⃣ Checking String
print("Is 'python' in sentence?", "python" in sentence)
print("Starts with 'welcome'?", sentence.startswith("welcome"))
print("Ends with 'python'?", sentence.endswith("python"))

print("\n---------------------")

# 9️⃣ Replace String
new_sentence = sentence.replace("python", "coding")
print("After replace:", new_sentence)

print("\n---------------------")

# 🔟 Removing Spaces
text2 = "   Hello Python   "
print("Before strip:", text2)
print("After strip:", text2.strip())

print("\n---------------------")

# 1️⃣1️⃣ Splitting String
data = "apple,banana,mango"
print("Split string:", data.split(","))

print("\n---------------------")

# 1️⃣2️⃣ String Formatting
age = 10
print("My age is", age)
print(f"My age is {age}")   # f-string
