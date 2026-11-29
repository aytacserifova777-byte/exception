data = ["12", "abc", "7.5", "", "-3", "10/2", "40"]
def to_number(value):
    try:
        return float(value)
    except ValueError:
        return None


valid =[]
invalid=[]
for value in data :
    result= to_number(value) 
    if result is None :
        invalid.append(value)
    else:
        valid.append(result)

print("Valid:", valid)
print("Invalid:", invalid)

print("Cəm:", sum(valid))

for x in valid:
    if x > 0:
        print(x ** 2)  