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
