def dispstudent(stno, sname, marks, course="python", dept="ECE"):
    print("{}\t{}\t{}\t{}\t{}".format(stno, sname, marks, course, dept))
# Main Program
print("-"*60)
print("Student Information :")
print("-"*60)
print("stno\tsname\tmarks\tcourse\tdept")
print("-"*60)
dispstudent(10, "Mallesh",84.56,"c")
dispstudent(20, "Pallavi",88.32)
dispstudent(30, "Yashuu",92.32,"java")
dispstudent(40, "Akki",95.32)
dispstudent(50, "Chinnu",98.32,"c++")
dispstudent(60, "Chelli",99.32)
print("-"*60)

# positional parameters 

def dispstudent(stno, sname, marks, course, dept):
    print("{}\t{}\t{}\t{}\t{}".format(stno, sname, marks, course, dept))
# Main Program
print("-"*60)
print("Student Information :")
print("-"*60)
print("stno\tsname\tmarks\tcourse\tdept")
print("-"*60)
dispstudent(10, "Mallesh",84.56,"Java","ECE")
dispstudent(20, "Akki",course="Python",marks=99.56,dept="CSE")
dispstudent(30,course="c++",marks=91.56,sname="Yashuu",dept="IT")
dispstudent(sname="Pallavi",course="c",stno="40",marks=96.56,dept="CSE")
print("-"*60)
def ck (*Names):
    for i in Names:
        print("Hello,{}".format(i))
ck("hyderabad") 
ck("kukatpally") 
ck("secunderabad") 
ck("ammerpet")    

def ck(**x):
    for k,v in x.items():
        print("{}\t{}".format(k,v))
ck(aname="chinnu")
ck(sno=72,sname="SY")
