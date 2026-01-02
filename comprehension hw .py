num = int(input("Enter a number: "))
odd_numbers = [i for i in range(num) if i % 2 != 0]
print("Odd numbers under", num, ":", odd_numbers)

fruits = ['apple', 'banana', 'cherry', 'mango']
capitalized_fruits = [fruit.capitalize() for fruit in fruits]
print("Updated fruit list:", capitalized_fruits)
