#4
'''import os
a = input()
b = input()
c = input()
d = input()
k = 0
if os.path.exists(a): k += 1
if os.path.exists(b): k += 1
if os.path.exists(c): k += 1
if os.path.exists(d): k += 1
print(k)
'''
#5
'''import os
name = input()
if not os.path.exists(name):
    print(-1)
else:
    text = open(name).read().split()
    print(len(text))
'''
#6
'''import os
name = input()
k = int(input())
if not os.path.exists(name):
    print(-1)
else:
    arr = open(name).read().split()
    if k >= 1 and k <= len(arr):
        print(arr[k - 1])
    else:
        print(-1)
'''
# print() test add .
