from utils import add, subtract, multiply, divide

print('Md. Faysal')
print('26 August, 2026')

print(add(10, 5))
print(subtract(10, 5))
print(multiply(10, 5))
try:
    print(divide(10, 5))
    print(divide(10, 0))
except ValueError as e:
    print(f"Error: {e}")