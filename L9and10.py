# Tuple is similar to a list.

# Packing
Tuple=(272,"Bricksfield Aptartments","Atlanta","Karnataka","50194-32")

for x in Tuple:
    print(x)

# Unpacking
houseno,aptno,city,state,pin = Tuple
print("")
print("HNO: ", houseno)
print("APT: ", aptno)
print("City: ", city)
print("state: ", state)
print("Pin: ", pin)

# A tuple can be created without using parentheses.
Name="Nandini",
my_tuple= 3,4.6,"dog",
print(my_tuple)
for i in my_tuple:
    print(i)

# Nested Index

n_tuple=("mouse",[8,6,4],[1,2,3])
print(n_tuple[0][3])  #s
print(n_tuple[1][1])  #6