#creating dictionary
# Empty dictionary
my_dict = {}           # or my_dict = dict()
print(my_dict)         # {}

# Adding key-value pair to empty dict
my_dict['name'] = "Rama"
print(my_dict)         # {'name': 'Rama'}

# Dictionary with integer keys
my_dict = {1: 'apple', 2: 'ball'}
print(my_dict)         # {1: 'apple', 2: 'ball'}
print(my_dict[1])      # 'apple'

# Dictionary with mixed keys
my_dict = {'name': 'John', 1: [2, 4, 3]}
print(my_dict['name']) # 'John'

# Using dict() constructor
my_dict = dict({1: 'apple', 2: 'ball'})
print(my_dict)

# From sequence of pairs
my_dict = dict([(1, "Apple"), (2, "Raju"), ("Name", "Ravi")])
print(my_dict)

#Accessing Elements
my_dict = {"name": "Rama", "age": 30}
print(my_dict["age"])        # 30

# Accessing a non-existing key → KeyError
# print(my_dict["address"])  # KeyError

# Safer access using get()
print(my_dict.get("address"))                     # None
print(my_dict.get("address", "Not found"))        # "Not found"

# Check if a key exists
print("age" in my_dict)   # True

#Modifying & Adding Items
my_dict = {1: "Rama", 2: "Krishna"}

# Modify by key
my_dict[1] = "Gopal"    # updates value for key 1

# Add new key
my_dict[3] = "Seetha"

print(my_dict)          # {1: 'Gopal', 2: 'Krishna', 3: 'Seetha'}

#Deleting Items
my_dict = {1: "Rama", 2: "Krishna"}

# Delete by key
del my_dict[1]
print(my_dict)          # {2: 'Krishna'}

# Delete entire dictionary variable
del my_dict
# print(my_dict)        # NameError: my_dict is not defined

