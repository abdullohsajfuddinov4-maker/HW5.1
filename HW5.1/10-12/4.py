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
