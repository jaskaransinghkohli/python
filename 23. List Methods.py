numbers = [1,2,3,4,5,100,0,12]
print(numbers)
numbers.sort()
print(numbers)
numbers.insert(0,900)
print(numbers)
numbers2 = numbers.copy()

numbers.append(10)
print(numbers2)



numbersList = [1,2,2,3,4,5,6,7,7,7,7,7,7,8,9]
value_of_number = []
for number in numbersList:
    if number not in value_of_number:
        value_of_number.append(number)
print(value_of_number)