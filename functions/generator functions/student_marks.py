def add_marks():
    for i in range(1,6):
        yield i*10
        
for i in add_marks():
    print(i)
