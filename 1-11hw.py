name = input()
city = input()
year = int(input())

d =  {'name': name,'city': city,'year': year}


print(d['name'], d['city'])
print(d)


n = int(input())

d = {}

for i in range(n):
    name, score = input().split()
    score = int(score)

    d[name] = score

print(d)
print(len(d))


prices = {"tea": 80,"coffee": 120,"water": 0}


product = input()

if product in prices:
    print(prices[product])
else:
    print("Not found")
    
    
points =  {"Ann": 12,"Bob": 8,"Cy": 12}


print(list(points.keys()))

total = 0

for score in points.values():
    total = total + score

print(total)

for name, score in points.items():
    if score >= 10:
        print(name, score)
        
        
s = input()

d = {}

for ch in s:
    if ch != " ":
        if ch in d:
            d[ch] = d[ch] + 1
        else:
            d[ch] = 1

print(d)



n = int(input())

d = {}

for i in range(n):
    product, quantity = input().split()
    quantity = int(quantity)

    d[product] = quantity

for product in list(d.keys()):
    if d[product] == 0:
        del d[product]

print(d)


words = input().split()

d = {}

for word in words:
    first = word[0]

    if first in d:
        d[first].append(word)
    else:
        d[first] = [word]

print(d)


n = int(input())

students = []

for i in range(n):
    name, score = input().split()
    score = int(score)

    student ={ 'name': name,'score': score}
    

    students.append(student)

count = 0

for student in students:
    if student['score'] >= 60:
        print(student['name'])
        count = count + 1

print(count)




n = int(input())

courses = {}

for i in range(n):
    course, student, score = input().split()
    score = int(score)

    if course in courses:
        courses[course].append(score)
    else:
        courses[course] = [score]

for course in courses:
    scores = courses[course]

    total = 0

    for score in scores:
        total = total + score

    average = total / len(scores)

    print(course, len(scores), format(average, ".1f"))
    
    
    
    n = int(input())

students = {}

for i in range(n):
    ID, name, score = input().split()
    score = int(score)

    students[ID] =  {'name': name,'score': score}
    

search_id = input()
new_score = int(input())

if search_id in students:
    students[search_id]['score'] = new_score
else:
    print("Unknown ID")

for ID in students:
    print(ID, students[ID]['name'], students[ID]['score'])
    
    
    
name = input()
year = int(input())
city = input()

d =  {'name': name,'year': year}


d['year'] = d['year'] + 1
d['city'] = city

print(d)


n = int(input())

d = {}

for i in range(n):
    product, revenue = input().split()
    revenue = int(revenue)

    d[product] = revenue

total = 0

for revenue in d.values():
    total = total + revenue

print(total)

for product, revenue in d.items():
    if revenue > 100:
        print(product, revenue)
        
        
n = int(input())

d = {}

for i in range(n):
    person, city = input().split()

    if city in d:
        d[city].append(person)
    else:
        d[city] = [person]

print(d)


a = {"pen": 2,"book": 1}

b = {
    "book": 3,
    "bag": 5}

c = {}

for product in a:
    c[product] = a[product]

for product in b:
    if product in c:
        c[product] = c[product] + b[product]
    else:
        c[product] = b[product]

print(c)
print(a)
print(b)


n = int(input())

d = {}

for i in range(n):
    parts = input().split()

    name = parts[0]
    grades = []

    for x in parts[1:]:
        grades.append(int(x))

    d[name] = grades

for name in d:
    if len(d[name]) > 0:
        print(name, max(d[name]))
    else:
        print(name, "No grades")
        
        
words = input().split()

d = {}

for word in words:
    word = word.lower()

    if word in d:
        d[word] = d[word] + 1
    else:
        d[word] = 1

if len(d) == 0:
    print("No words")
else:
    max_word = ""
    max_count = 0

    for word in d:
        if d[word] > max_count:
            max_count = d[word]
            max_word = word

    print(max_word, max_count)
    
    

    
    