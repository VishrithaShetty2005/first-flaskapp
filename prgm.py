f=["apple","banana","grapes"]
print(f)
for i in f:
     print(i)
     print(f[-1])

     f.append("mango")
     print(f)
     print(len(f))
     
     f.insert(1,"orange")
     print(f)
     o=f.remove("mango")
     print(f)
     f.pop(1)
     print(f)  
     f.clear()
     print(f)
