class person :
    def __init__(self , name , age):
        self.name = name
        self.age = age
        


class student :
    university = 'kfu'
    def __init__(self,name):
        self.name = name
s1 = student('ali')
s2 = student('ana')
print(s1.university)
print(s2.university)
print(s1.name)


#15.5
def avarage(scores):
    if len(scores) == 0:
        return None
    total = 0
    for score in scores:
        total += score
    return total / len(scores)
print(avarage([80 , 100]))
print(avarage([]))

#15.6
def count_words(text):
    counts = {}
    words = text.lower().split()
    for word in words:
        if word in words:
            counts[word] += 1
        else:
            counts[word] = 1
    return counts
print(count_words('Red red blue'))
print(count_words('red'))

#15.7
def with_bouns(scores , bouns):
    result  = []
    for score in scores :
        new_score = score + bouns
        if new_score > 100:
            new_score = 100
        result.append(new_score)
    return result
scores = [80 , 98]
print(with_bouns(scores , 5))
print(scores)

#15.8
def average(scores):
    if len(scores) == 0:
        return None
    total = 0
    for score in scores:
        total += score
    return total / len(scores)
def summary(scores):
    if len(scores) == 0:
        return{'count': 0 , 'average':0 , 'highest':0}
    result = {'count': len(scores) , 'average':average(scores) , 'highest':max(scores)}
    return result
print(summary([80 ,100]))
print(summary([]))

#15.1H
def to_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * 5 /9
    return celsius
print(to_celsius(32))
print(to_celsius(212))

#H15.2
def count_positive(nums):
    count = 0
    for num in nums:
        if num > 0:
            count += 1
    return count
print(count_positive(-1 , 0 , 3 , 5))
print(count_positive([]))

#H15.3
def greeting(name , prefix='hello'):
    return prefix + ',' +name + '!'
print(greeting('mia'))
print(greeting('mia' , prefix = 'hi'))

#15H4
def is_prime(n):
    if n < 2:
        return False
    for i in range (2 , n):
        if n % i == 0:
            return False
    return True
print(is_prime(2))
print(is_prime(1))
print(is_prime(9))
print(is_prime(7))

#H15.5
def merge_count(a , b):
    result = a.copy()
    for key in b:
        if key in result:
            result[key] += b[key]
        else:
            result[key] = b[key]
    return result
a  = {'a':2 , 'b':1}
b = {'b':3}
print(merge_count(a,b))
print(a)
print(b)


#15.6h
def find_student(students, sid):
    for student in students:
        if student["id"] == sid:
            return student

    return None


students = [{"id": "s01", "name": "Mia"},{"id": "s02", "name": "John"},{"id": "s03", "name": "Sara"}]

student = find_student(students, "s01")

if student is not None:
    print(student["name"])
else:
    print("Unknown ID")


student = find_student(students, "s99")

if student is not None:
    print(student["name"])
else:
    print("Unknown ID")