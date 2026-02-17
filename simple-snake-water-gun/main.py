'''
1 for snake
0 for gun
-1 for water
'''

"Detailed portion"
revdict = { 1:"Snake", 0:"Gun", -1:"Water"}
print("""Tips:
        s for snake
        g for gun
        w for water""")

import random
computerinpt = random.choice([1, -1, 0])

print()

userinpt = input("Enter your choice:").capitalize()


gamedict = { 'S':1,'G':0,'W':-1 }

print()
if (userinpt!='S'  and userinpt!='G' and userinpt!='W'):
    print("You pressed the wrong keyword.")

else:

    # gameinpt = gamedict.get(userinpt)
    gameinpt = gamedict[userinpt]

    cmptip = revdict[computerinpt]
    print()
    print(f"Computer choosed {cmptip}\n You choosed {revdict[gameinpt]}")

    print()



    if (computerinpt==0 and gameinpt==1):
        print("You won!")
    elif (computerinpt==0 and gameinpt==0): 
        print("You drawed!")
    elif (computerinpt==0 and gameinpt==-1):
        print("You losed!")
    elif (computerinpt==-1 and gameinpt==1):
        print("You won!")
    elif (computerinpt==-1 and gameinpt==0):
        print("You won!")
    elif (computerinpt==-1 and gameinpt==-1):
        print("You drawed!")
    elif (computerinpt==1 and gameinpt==1):
        print("You drawed!")
    elif (computerinpt==1 and gameinpt==0):
        print("You losed!")
    elif (computerinpt==1 and gameinpt==-1):
        print("You losed!")

