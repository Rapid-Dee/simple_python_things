from time import *
i = 0
while True:
    m = ((i*72) // 60) % 60
    h = ((i*72) //3600 -1) % 24 +1
    d = ((i*72) //3600) //24
    if m%15==0:
        print(f"day:{d}, {h}:{m}")
    i+=1
    sleep(1)