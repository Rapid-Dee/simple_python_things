resolution=16
buff=[]
for y in range(resolution):
	buff.append([])
	for x in range(resolution):
		buff[y].append(0)
center=resolution//2
for y in range(resolution):
	for x in range(resolution):
		distx=abs(x-center)
		disty=abs(y-center)
		d=(distx**2+disty**2)**0.5
		if d<16 and d>8 or d<3:
			buff[y][x]="#"
		else:
			buff[y][x]=" "
for i in buff:
	i="".join(i)
	for j in i:
		print(j*2,end="")
	print("")