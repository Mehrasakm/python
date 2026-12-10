def area(width , height):
    return(width , height)
print(area(3 , 4))
print(area( 0 , 5))

def format_name(first , last):
    first = first.strip().split()
    last = last.strip().split()
    return(first , ' ' , last)
name  = format_name('mia', ' ','lee')
print(name)

def final_price(price , percent =10):
    discount = price * percent /100
    return price - discount
print(final_price(100))
print(final_price(100 , 20))
print(final_price , percent = 30)


def avarage(scores):
    if not scores:
        return None
    total = sum(scores)
    return total / len(scores)
print(avarage([]))
print(avarage([80 , 100]))


def contains_even(nums):
    for i in nums:
        if i % 2 == 0:
            return True
        return False
    

def is_valid_score(score):
    return 0 <= score <= 100
print(is_valid_score(0))
print(is_valid_score(100))
print(is_valid_score(-1))
print(is_valid_score(101))
