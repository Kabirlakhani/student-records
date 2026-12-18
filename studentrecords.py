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
addstud("Kabir",20)
addstud("Kabira",23)
display()