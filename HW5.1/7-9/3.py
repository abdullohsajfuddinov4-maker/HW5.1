#7
'''name = input()
arr = open(name).read().split()
print(arr[0], arr[1], arr[-1], arr[-2])
'''
#8
'''f1 = input()
f2 = input()
a = open(f1).read().split()
f = open(f2, "w")
f.write(a[0] + "\n")
f.write(a[-1] + "\n")
f.close()
'''
#9
'''
import os
a = input()
b = input()
if os.path.exists(a):
    ex = a
    new = b
else:
    ex = b
    new = a
arr = open(ex).read().split()
f = open(new, "w")
f.write(arr[0] + "\n")
f.write(arr[-1] + "\n")
f.close()
'''
