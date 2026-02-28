def decode():
    i = 0
    name = input("Enter the anything in characters:")

    original = name
    
    for i in range(len(name)):
     rotates=name[i:]+name[:i]
     print(rotates)
     if(rotates==original):
        break

decode()