subject = ["Math", "Science", "English", "History", "Art"]

subject.append("Physical Education")
print("Them mon hoc moi: ", subject[-1])
subject.remove("Art")
print("Xoa mon hoc: ", "Art")
x = subject.pop(1)
print("Sau khi xoa: ", x)

print("In danh sach mon hoc:")

for i in range(len(subject)):
    print(i + 1, subject[i])

print("So luong mon hoc: ", len(subject))
