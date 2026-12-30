marks=[32,53,65,11,57,43,22,86,21,98]

for index,i in enumerate(marks):
    print(index,i)

    if index==5:
        print()
        break
    
marks=[32,53,65,11,57,43,22,86,21,98]

for index,i in enumerate(marks, start=1):
    print(index,i)

    if index==5:
        break
