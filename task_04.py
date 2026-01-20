fruits = ["apple", "banana"]
fruits.append("mango")
print(fruits)

friends = ["arpit","abhishek"]
friends.append("shritej")
print(friends)

print()

#_____CREAR

fruits = ["apple", "banana", "mango"]
fruits.clear()
print(fruits)

friends = ["arpit","abhishek","shritej"]
friends.clear()
print(friends)

print()

#_____INSERT

fruits = ["apple", "banana"]
fruits.insert(1,"orange")
print(fruits)

friends = ["arpit","abhishek","shritej"]
friends.insert(1,"tanu")
print(friends)


print()

#_____EXTEND

fruits = ["apple", "banana"]
fruits.extend(["mango", "grapes"])
print(fruits)

friends = ["arpit","abhishek"]
friends.extend(["tanu","shritej"])
print(friends)

print()

#_____REMOVE

fruits = ["apple", "banana", "mango"]
fruits.remove("banana")
print(fruits)

friends = ["arpit","abhishek","shritej"]
friends.remove("shritej")
print(friends)

print()

#_____POP

fruits = ["apple", "banana", "mango"]
fruits.pop()
print(fruits)

friends = ["arpit","abhishek","shritej"]
friends.pop()
print(friends)

print()

#_____INDEX

nums = [10, 20, 30]
print(nums.index(20))

nums = [10, 40,1,67,9,20, 30]
print(nums.index(20))

print()

#_____COUNT

nums = [1, 2, 2, 3]
print(nums.count(2))

nums = [3, 1, 1, 1, 1, 1, 1, 3]
print(nums.count(1))

print()

#_____SORT

nums = [4, 1, 3, 2]
nums.sort()
print(nums)

nums = [4, 3, 5, 7, 1, 9, 2, 5, 3,  1, 3, 2]
nums.sort()
print(nums)


print()

#_____REVERSE

nums = [1, 6, 3]
nums.reverse()
print(nums)

nums = [15, 33, 5, 4, 22, 2 ]
nums.reverse()
print(nums)

print('-'*100) #-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-

l2 = list(range(1, 10))
print(l2)

#_____APPEND

l2.append(10)
print(l2)

print()


#_____INSERT

l2.insert(0, 0)
print(l2)



print()

#_____EXTEND

l2.extend([10,11])

print()

#_____REMOVE
print(l2)
l2.remove(10)
print(l2)

print()

#_____POP

l2.pop(2)
print(l2)

print()

#_____INDEX

print(l2.index(7))

print()

#_____COUNT

print(l2.count(3))

print()

#_____SORT

l2.sort()
print(l2)

print()

#_____REVERSE

l2.reverse()
print(l2)

#_____CREAR

l2.clear()
print(l2)

print('-'*100) #-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_

l3 = list(range(1, 50, 5))
print(l3)

#_____APPEND

l3.append(51)
print(l3)

print()

#_____INSERT

l3.insert(1, 3)
print(l3)

print()

#_____EXTEND

l3.extend([56, 61])
print(l3)

print()

#_____REMOVE

l3.remove(21)
print(l3)

print()

#_____POP

l3.pop(3)
print(l3)

print()

#_____INDEX

print(l3.index(31))

print()

#_____COUNT

print(l3.count(11))

print()

#_____SORT

l3.sort()
print(l3)

print()

#_____REVERSE

l3.reverse()
print(l3)

#_____CREAR

l3.clear()
print(l3)

print('-'*100) #-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_

l4 = [['a','b'], [1,2]]
print(l4)

#_____APPEND

l4.append([3,4])
print(l4)

print()

#_____INSERT

l4.insert(1, ['x','y'])
print(l4)

print()

#_____EXTEND

l4.extend([['c','d'], [5,6]])
print(l4)

print()

#_____REMOVE

l4.remove(['a','b'])
print(l4)

print()

#_____POP

l4.pop(0)
print(l4)

print()

#_____INDEX

print(l4.index([1,2]))

print()

#_____COUNT

print(l4.count([1,2]))

print()

#_____REVERSE

l4.reverse()
print(l4)

#_____COPY

l44 = l4.copy()
print(l44)

#_____CREAR

l4.clear()
print(l4)

print('-'*100) #-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_

l5 = [list(range(1,5)), [[1,2], ['5']]]
print(l5)

#_____APPEND

l5.append(['a','b'])
print(l5)

#_____COUNT

print(l5.count([1,2,3,4]))


print()

#_____INSERT

l5.insert(1, ['new'])
print(l5)

print()

#_____EXTEND

l5.extend([[10,20], ['x']])
print(l5)

print()

#_____INDEX

print(l5.index([[1,2], ['5']]))

print()
#_____REMOVE

l5.remove([[1,2], ['5']])
print(l5)

print()

#_____POP

l5.pop(0)
print(l5)

print()

#_____REVERSE

l5.reverse()
print(l5)

#_____COPY

l55 = l5.copy()
print(l55)

#_____CREAR

l5.clear()
print(l5)
