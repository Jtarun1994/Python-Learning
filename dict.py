d = {"id":1, "name": "Tarun"}
print(d)
print(type(d))
print(isinstance(d, dict))

d1 = {}
print(d1)

print(d.get("name"))

d["salary"] = 128000
print(d)

d["salary"] = 150000
print(d)

d["age"] = 31
print(d)

d.pop("age")
print(d)

del d["salary"]
print(d)

d["salary"] = 150000
d["age"] = 31
print(d.keys())
print(d.values())
print(d.items())
d.update({"age":32})
print(d)
d.clear()
print(d)