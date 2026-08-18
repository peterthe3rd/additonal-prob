def eat(a,b):
    if a==1:
        probstudent=0.3
        if b==1:
            probdining=0.75
        else:
            probdining=0.25
        print("prob of student who is freshman eating in dining hall:", probdining)

    if a==2:
        probstudent=0.7
        if b==1:
            probdining=0.6
        else:
            probdining=0.4
        print("prob of student who might be a freshman eating in dining hall:", probdining)
    prob_a_b=probstudent*probdining
    return prob_a_b
print("prob of any event occuring.Select your choice:")
print("is this student a freshman\n1.Yes\n2.no")
a=int(input('enter your choice 1 or 2:'))
print("is this student eating in dining hall\n1.Yes\n2.no")
b=int(input("enter your choice 1 or 2:"))
print("prob of both events occurring:", eat(a,b))