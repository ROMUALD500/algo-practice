import sys

# print(sys.getsizeof([]))
# print(sys.getsizeof([0, [3,4,9,10,38]*1000]))


# a = []

# print(len(a), (sys.getsizeof(a) - 56) // 8)
# a.insert(0,1)
# print(len(a), (sys.getsizeof(a) - 56) // 8)
# a.append(6)
# print(len(a), (sys.getsizeof(a) - 56) // 8)

# for i in range(70):
#     cap = (sys.getsizeof(a) - 56) // 8
#     print(len(a),cap)
#     a.append(i)
 

# nums = [4,2,9,19,4]
# print(4 in nums)


# y = nums[2:5]
# print(sys.getsizeof(y) - 56)
# print(y)

# x = [6,7,2]
# y = x
# y.append(9)
# print(x)

# print ([[0] * 3])
# print ([[0] * 3] * 3)

# grid = [[0] * 3] * 3
# grid[0][1] = 1
# print(grid)


# a = [[0] * 3 for _ in range(3)]

# a[0][0] = 1
# print(a)


# class Node:
#     def __init__(self, value):
#         self.value = value
#         self.next = None


# n1 = Node(10)
# n2 = Node(20)
# n3 = Node(30)
# n1.next = n2
# n2.next = n3


# # currentnode = n1

# # while currentnode.next is not None:
# #     print(currentnode.value)
# #     currentnode = currentnode.next

# # print(currentnode.value)

# # stack =  []
# # stack.append(10)
# # stack.append(20)
# # stack.append(30)

# # print(stack)
# # print(stack.pop())




# def isSyntaxCorrect(text):

#     pairs = {
#         ")" : "(",
#         "]" : "[",
#         "}" : "{"
#     }

#     stack = []

#     for char in text:
#         if char in "([{":
#             stack.append(char)
#         elif char in ")]}" :
#             if not stack or pairs[char] != stack.pop():
#                 return False

#     return len(stack == 0)


# text = "[( { } ) ]"

# if isSyntaxCorrect(text):
#     print("The syntaxe is correct ! ")
# else:
#     print("The syntaxe has an error !")


# from collections import deque

# queu = deque()
# queu.append(2)
# queu.append(5)
# queu.append(10)
# queu.append(3)

# print(queu.popleft())
# print(queu)


# ==== Hash Table ====

