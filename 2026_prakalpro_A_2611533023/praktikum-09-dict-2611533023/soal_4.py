class_list = input().split()
sumitted_list = input().split()

class_set = set(class_list)
sumitted_set = set(sumitted_list)
not_sumitted_set= class_set - sumitted_set

print(f"sumitted: {len(sumitted_set)} student")
print(f"not sumited: {len(not_sumitted_set)} student")

for student in class_list:
    if student not in sumitted_set:
        print(student)