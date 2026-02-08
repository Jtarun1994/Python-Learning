nums = [1, 2, 3, 4, 5]

# list comprehension
squares = [n*n for n in nums]
print(squares)

# with condition
evens = [n for n in nums if n%2 == 0]
print(evens)

# if-else
labels = ["even" if n%2 == 0 else "odd" for n in nums]
print(labels)

# set comprehension
num_set = (1,2,2,3,4)
print(num_set)

squares = {n*n for n in num_set}
print(squares)

unique = {n for n in num_set}
print(unique)

#dict
square_map = {n:n*n for n in nums}
print(square_map)

prices = {"apple":100, "mango":40, "banana":60}
disctounted_price = {k:v*0.9 for k,v in prices.items()}
print(disctounted_price)

#nested comprehension
pairs = [(i,j) for i in [1,2] for j in [3,4]]
print(pairs) 