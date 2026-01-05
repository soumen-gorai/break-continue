#break statement after the print statement
for i in range(30):
    print("5 X",i,"=",5*i)
    if (i==15):
        break
print("out from the loop")

#break statement before the print statement
for i in range(30):
    if (i==15):
        break
    print("5 X",i,"=",5*i)
print("out from the loop")

#cntinue statement 
for i in range(30):
    if (i==15):
        print("out from the loop")
        continue
    print("5 X",i,"=",5*i)

        
