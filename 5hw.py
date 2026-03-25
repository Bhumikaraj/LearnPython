#quest1
list1 = [1,2,3, "hi","bye"]
print("original list: ", list1)

list1.append("sup")
list1.insert(1, "babe")
print("list after adding sup to end and babe in 2nd pos: ", list1)

list1.pop(2)
print("List after removing 3rd item from list: ",list1)


#quest2

list2 = [100,3,301,66,57]

list2.sort(reverse = True)
print("After descending order sorting: ", list2)
list2.reverse()

print("After reversing the descending sorted list: ", list2)