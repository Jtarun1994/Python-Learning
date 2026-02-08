num = [1,2,3,4,5]

print("this is for looping the variable")
for n in num:
    print(n)

print("this is range")
for i in range(5):
    print(i)

print("this is range but skipping")
for i in range(1,5):
    print(i)

print("this is range with step")
for i in range(1,10,2):
    print(i)

l1 = [10, 20, 30]

print("List")
for i in l1:
    print(i)

s1 = {10, 20, 30}
print("Set")
for i in s1:
    print(i)

t1 = (10, 20, 30)
print("Tuple")
for i in t1:
    print(i)

d = {"id":1, "name": "Tarun"}
print("Dict - Key")
for k in d:
    print(k)

print("Dict - Values")
for v in d.values():
    print(v)

print("Dict - Items")
for k,v in d.items():
    print(k,v)


print("While")
i = 0
while i < 5:
    print(i)
    i += 1

print("Break")
for i in range(10):
    if i == 7:
        break
    print(i)

print("Continue")
for i in range(10):
    if i == 7:
        continue
    print(i)

print("Pass")
for i in range(10):
        pass
print(i)

