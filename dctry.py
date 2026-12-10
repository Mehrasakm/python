empty = {}
student = {'name : mia'}
other = dict(name='leo , year =3')
pairs  = [('x', 10) , ('y' , 20)]
coords = dict(pairs)
print(coords)
print(type(empty))

grade = {'mia': 84 , 'leo':0}
print(grade.get('zeo'))
print(grade.get('zeo',0))
print(grade.get('leo',100))
if 'zeo'in grade :
    print(grade['zeo'])
else:
    print('not fount')
    
grades = {'mia':84 , 'leo':91}
grades['zeo'] = 77
grades['mia'] = 90
remove = grades.pop('leo')
print(remove)
del grades ['zeo']
print(grades)



gardes = {'mia':84 , 'keo':91 , 'zoe':87}
print(list(grades.values()))

total = 0
for i in grades.values():
    total+=i
    print(total)
    
    
grades = {'mia':84 , 'leo':91}
print(list(grades.items()))

for name,score in grades.items():
    print(f'{name} , {score}')
    

d= {'a':1 , 'b':2}
view = d.keys()
snapshot = list(view)
d['c']= 3
print(list(view))
print(snapshot)

counts = {}
for ch in 'abaac':
    counts[ch] = counts.get(ch , 0) + 1
    
