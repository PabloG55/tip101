def helloWorld():
    print("Hello, World!")

helloWorld()

def todays_mood():
    mood = "🫥"
    print("Today's mood: " + mood)

todays_mood()

def print_menu(menu):
    print("Lunch today is: " + menu)

print_menu("🍕")

def sum(a, b):
    return a + b

res = sum(13, 27)
print("The sum is: " + str(res))
res2 = sum(res, res)
print("The double is: " + str(res2))

def product(a, b):
    return a * b

print(product(22, 7))

def classify_age(age):
    if age < 18:
        return "child"
    else:
        return "adult"

output = classify_age(18)
print(output)
output = classify_age(7)
print(output)
output = classify_age(50)
print(output)

def what_time_is_it(hour):
    if hour == 2:
        return "taco time 🌮"
    elif hour == 12:
        return "peanut butter jelly time 🥪"
    else:
        return "nap time 😴"

time = what_time_is_it(2)
print(time)
time = what_time_is_it(7)
print(time)
time = what_time_is_it(12)
print(time)

def blackjack(score):
    if score == 21:
        print("Blackjack!")
    elif score > 21:
        print("Bust!")
    elif score >= 17 and score < 21:
        print("Nice hand!")
    else:
        print("Hit me!")

blackjack(21)
blackjack(24)
blackjack(19)
blackjack(10)

def get_first(lst):
    if len(lst) == 0:
        return None
    
    return lst[0]

print(get_first([3,1,6,7,5]))

def get_last(lst):
    if len(lst) == 0:
        return None
    
    return lst[-1]

print(get_last([3,1,6,7,5]))

def counter(stop):
    for i in range(1, stop + 1):
        print(i)

counter(7)

def sum_ten():
    res = 0
    for i in range(1, 11):
        res += i
    
    return res

print(sum_ten())

def sum_positive_range(stop):
    res = 0
    for i in range(1, stop + 1):
        res += i
    
    return res

print(sum_positive_range(6))

def sum_range(start, stop):
    res = 0
    for i in range(start, stop + 1):
        res += i
    
    return res

print(sum_range(3, 9))

def print_negatives(lst):
    count = 0
    for num in lst:
        if num < 0:
            print(num)
            count += 1
    if count == 0:
        print(None)

print_negatives([1,2,3,4,5])
