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


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Personne():
    def hello(self):
        print("Hello !")


p1 = Personne()
p1.hello()