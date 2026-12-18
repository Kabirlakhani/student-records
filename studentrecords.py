s=[]
def addstud(name, marks):
    s.append(
        {
            "name":name,
            "marks":marks}
        )
def display():
    for x in s:
        print(x["name"],x["marks"])

def avge():
    t=0
    c=0
    for x in s:
        t+=x["marks"]
        c+=1
    return t/c
addstud("Kabir",20)
addstud("simuth",3)
addstud("ding",13)
addstud("aashna",10)
addstud("Kabira",23)
display()
print(avge())