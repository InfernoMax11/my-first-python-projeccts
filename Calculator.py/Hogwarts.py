# students = ["Hermione","Harry","Ron"]
# [] = list(array)
# {} = Dictionary
# len = lenght, it made for dynamically having lenght of list
# for i in range(len(students)):
#    print(i + 1,students[i])
students = [
    {"Name": "Hermione","House": "Gryffindor","Patronus": "Otter"},
    {"Name": "Harry","House": "Gryffindor","Patronus": "Stag"},
    {"Name": "Ron","House": "Gryffindor","Patronus": "Jack rassell terrier"},
    {"Name": "Draco","House": "Slytherine","Patronus": None}
]
for student in students:
    print(student["Name"],student["House"], student["Patronus"],sep=", ")


