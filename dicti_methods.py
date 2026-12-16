#common dictionary methods
d = {1: "ram", 2: "Seetha"}

# items() → view of (key, value) pairs
print(d.items())    # dict_items([(1, 'ram'), (2, 'Seetha')])

# keys() → view of keys
print(d.keys())     # dict_keys([1, 2])

# values() → view of values
print(d.values())   # dict_values(['ram', 'Seetha'])
# get(key, default)
print(d.get(3))                         # None
print(d.get(3, "Please check the key"))# "Please check the key"

# pop(key) already shown above
d = {1: "ram", 2: "Seetha"}
d.popitem()     # removes and returns last inserted (Python 3.7+)
# setdefault(key, default)
d = {1: "ram", 2: "Seetha"}
print(d.setdefault(11, "Rama Krishna"))  # adds key 11 if missing
print(d.setdefault(2, "Harini"))         # returns existing value for 2
# update() merges another dict (overwrites existing keys)
d1 = {1: "ram", 2: "Seetha"}
d2 = {2: "Raju", 4: "Harini"}
d1.update(d2)   # d1 becomes {1:'ram', 2:'Raju', 4:'Harini'}
# copy() → shallow copy; assignment creates reference
d1 = {1: "Ram", 2: "Krishna"}
d2 = d1.copy()
d3 = d1          # d3 references same object as d1
# clear()
d1.clear()       # {}