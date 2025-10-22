members=["Tung","Lime","Tam","Manh","Anh"]
print("List of members : ", members )

total = len(members)
print("There are %d members in the list" % total)

first_member = members[0]
second_member = members[1]
last_member = members[-1]
print("First member: ", first_member)
print("Second member: ", second_member)
print("Last member: ", last_member)

print(members[1:4])  # Lấy phần tử từ vị trí 1 đến vị trí 3 (không bao gồm vị trí 4)
print(members[-3:])   # Lấy 3 phần tử cuối cùng của danh sách

for i in range(len(members)):
    print("Member %d: %s" % (i+1, members[i]))
