#1
'''
s = input()
try:
    f = open(s, "w")
    f.close()
    print(True)
except:
    print(False)


        '''
#2
'''
name = input()
n = int(input())
f = open(name, "w")
i = 1
while i <= n:
    f.write(str(i * 2) + "\n")
    i = i + 1
f.close()
'''
#3
'''name = input()
A = float(input())
D = float(input())
f = open(name, "w")
i = 0
while i < 10:
    f.write(str(A + i * D) + "\n")
    i = i + 1
f.close()
'''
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
#10
'''src = input()
new = input()
arr = open(src).read().split()
f = open(new, "w")
i = len(arr) - 1
while i >= 0:
    f.write(arr[i] + "\n")
    i -= 1
f.close()
'''
#11
'''src = input()
f1 = input()
f2 = input()
arr = open(src).read().split()
o = open(f1, "w")
e = open(f2, "w")
i = 1
for x in arr:
    if i % 2 == 1:
        o.write(x + "\n")
    else:
        e.write(x + "\n")
    i += 1
o.close()
e.close()
'''
#12
'''
src = input()
f1 = input()
f2 = input()
arr = list(map(int, open(src).read().split()))
a = open(f1, "w")
b = open(f2, "w")
for x in arr:
    if x % 2 == 0:
        a.write(str(x) + "\n")
    else:
        b.write(str(x) + "\n")
a.close()
b.close()
'''