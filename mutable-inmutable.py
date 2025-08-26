# -------------------------------
# Mutable vs Immutable in Python
# -------------------------------

# 🔹 String (Immutable)
Y = "Ayesha Rafique"
print("String Example:")
print(Y, id(Y))   # prints value and memory address

Y = "AYESHA ME"   # creates a NEW object
print(Y, id(Y))   # different address → new object created
print()

# 🔹 Float (Immutable)
x = 10.5
print("Float Example:")
print(x, id(x))

x = x * 2   # creates a NEW object
print(x, id(x))   # different address → new object created
print()

# 🔹 Tuple (Immutable)
print("Tuple Example:")
t = (1, "ash", 3.7)
print(t, id(t))   # tuple as a whole has one address
print("First element:", t[0])
print("Second element:", t[1])
print("Third element:", t[2])

# ❌ Uncommenting below will cause an error (cannot modify tuple)
# t[0] = 99
print()

# 🔹 Boolean (Immutable)
print("Boolean Example:")
flag = True
print(flag, id(flag))

flag = not flag   # creates a NEW object
print(flag, id(flag))   # different address → new object created
print()

# -------------------------------
# Visualization:
# Immutable → new object created
# Mutable → modifies in place
# -------------------------------
