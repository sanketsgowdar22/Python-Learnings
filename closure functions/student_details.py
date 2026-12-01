def student_details(name):
    print(f"The details of Student : {name}")
    def calculate_marks(m1,m2,m3):
        total = m1+m2+m3
        print(f"Total marks = {total}")
        percentage = total*0.3
        print(f"Overall percentage of {name} is {percentage}")
    
    return calculate_marks

student1 = (student_details("Sanket"))
student1(89,88,80)


        
