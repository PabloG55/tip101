


from math import sqrt
import math


def print_list(lst):
    for string in lst:
        print(string)
    
print_list(["squirtle", "gengar", "charizard", "pikachu"])

def doubled(lst):
    for n in lst:
        print(n * 2)

doubled([1,2,3])

def doubled(lst):
    res = []
    for n in lst:
        res.append(n * 2)
    return res

lst = [1,2,3]
new_lst = doubled(lst)
print(new_lst)

def flip_sign(lst):
    res = []
    for n in lst:
        res.append(n * -1)
    return res

lst = [1,-2,-3,4]
flipped_lst = flip_sign(lst)
print(flipped_lst)

def max_difference(lst):
    if not lst:
        return 0
    
    largest = lst[0]
    smallest = largest

    for n in lst[1:]:
        if n > largest:
            largest = n
        if n < smallest:
            smallest = n
    
    return largest - smallest


lst = [5,22,8,10,2]
max_diff = max_difference(lst)
print(max_diff)


# Write a function count_less_than() that 
# takes in a list of integers numbers and an 
# integer threshold as parameters and returns 
# the number of items in numbers that are less than threshold.

def count_less_than(numbers, threshold):
    count = 0
    for n in numbers:
        if n < threshold:
            count += 1
    
    return count

numbers = [12,8,2,4,4,10]
counter = count_less_than(numbers,5)
print(counter)

# Write a function get_evens() that takes in a list of integers 
# lst as a parameter and returns a list of all even numbers in the list.

def get_evens(lst):
    if not lst:
        return 0
    res = []
    for n in lst:
        if n % 2 == 0:
            res.append(n)

    return res

lst = [1,2,3,4]
evens_lst = get_evens(lst)
print(evens_lst)

def multiples_of_five():
    for n in range(1, 101):
        if n % 5 == 0:
            print(n)

multiples_of_five()

# Write a function find_divisors() that takes in an integer n 
# as a parameter that returns a list of all divisors of n.


def find_divisors(n):
    if n <= 0:
        return []
    res = []
    for e in range(1, n + 1):
        if n % e == 0:
            res.append(e)

    return res

def find_divisors_improved(n):
    if n <= 0:
        return []
    divisors = set()
    for i in range(1,  int(math.sqrt(n)) + 1):
        if n % i == 0:
            divisors.add(i)
            divisors.add(n // i)

    return sorted(list(divisors))

lst = find_divisors(6)
print(lst)


# Write a function fizzbuzz() that takes in an integer n as a parameter and prints the numbers from 1 to n.
# For multiples of 3, print "Fizz" instead of the number.
# For multiples of 5, print "Buzz" instead of the number.

def fizzbuzz(n):
    for i in range(1, n + 1):
        if i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

fizzbuzz(13)

# Write a function print_indices() that takes in an integer list lst 
# as a parameter and prints out the index of each item in the given list.

def print_indices(lst):
    for i in range(len(lst)):
        print(i)


lst = [5,1,3,8,2]
print_indices(lst)

# Write a function linear_search() that takes in a list lst 
# and value target as parameters. The function returns the 
# index of target in lst if found. If target is not found in lst, return -1.

def linear_search(lst, target):
    for i in range(len(lst)):
        if target == lst[i]:
            return i

    return -1

lst = [1,4,5,2,8]
position = linear_search(lst,5)
print(position)