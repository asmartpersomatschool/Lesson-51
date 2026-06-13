#A Python program with six PARTs that demonstrates all six bitwise concepts in sequence: converting integers to clean binary display, running AND and OR on two numbers and reading the bit-by-bit result, flipping all bits with NOT and detecting differences with XOR, doubling and halving with left and right shift, checking odd/even with a single XOR, and counting how many bits a number uses with a right-shift loop.
def show_bin(val, label=""):
    print(f"{label:>20} : {val:>3} = {val:08b}")
print("=== PART 1: Clean Binary Display ===")
num = 42
show_bin(num, "Decimal 42 is")
print()
print("=== PART 2: AND & OR ===")
a, b = 12, 10
show_bin(a, "a")
show_bin(b, "b")
print("-" * 32)
show_bin(a & b, "a & b (AND)")
show_bin(a | b, "a | b (OR)")
print()
print("=== PART 3: NOT & XOR ===")
x, y = 15, 6
show_bin(x, "x")
show_bin(y, "y")
print("-" * 32)
show_bin(~x & 0xFF, "~x (NOT)")
show_bin(x ^ y, "x ^ y (XOR)")
print("Notice XOR detects differences: mismatched bits become 1.")
print()
print("=== PART 4: Doubling and Halving ===")
val = 5
show_bin(val, "Starting value")
show_bin(val << 1, "val << 1 (Double)")
show_bin(val >> 1, "val >> 1 (Halve)")
print()
print("=== PART 5: Odd/Even Check with XOR ===")
for test_num in [4, 7]:
    is_odd = (test_num ^ 1) == (test_num + 1)
    status = "Odd" if is_odd else "Even"
    print(f"{test_num:08b} ({test_num}) is {status}")
print()
print("=== PART 6: Counting Used Bits ===")
count_num = 255
temp = count_num
bits_used = 0

while temp > 0:
    bits_used += 1
    temp >>= 1
print(f"Number {count_num} ({count_num:08b}) requires {bits_used} bits to represent.")