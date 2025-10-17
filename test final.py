

string = "banana"
count = string.count('a')
print(f"The character 'a' occurs {count} times in '{string}'.")




even_numbers = [2, 4, 6, 8]

sum_squares = sum(x**2 for x in even_numbers)

print("The sum of squares of", even_numbers, "is", sum_squares)





result = 1
for i in range(1, 6):  
    result *= i

print("Factorial of 5 is", result)





lst = [1, 2, 3, 4, 5]
target = 4

if target in lst:
    print(f"{target} is present in the list.")
else:
    print(f"{target} is not present in the list.")






def is_palindrome(word):
    
    return word == word[::-1]

word = "malayalam"

if is_palindrome(word):
    print(f'"{word}" is a palindrome.')
else:
    print(f'"{word}" is not a palindrome.')
