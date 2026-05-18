# n = open("file.txt","rt")
# print(n.readline())
# n.readline()
# print(n.readline())
# print(n.readline())
# n.close()

n = open("write.txt","at")
n.write("this is appended text")
n.close()
n = open("write.txt","rt")
print(n.read())# this will give an error because the file is opened in write mode
n.close()

import os
os.remove("write.txt")