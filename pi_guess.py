from math import *
s=str(pi)[2:]
print("3. -")
while True:
	if len(s)==0:
		print("you won!")
		break
	i=str(input())
	if s[0]!=i[0]:
		 break
	else:
		s=s[1:]
print("game over")