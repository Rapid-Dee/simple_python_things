MEM = (
"OK;","ACCEPTED;","DENIED;","FOUND;", #0x00 - 0x0f
"NOT FOUND;","FALSE;","TRUE;","TIMEOUT;",
"LOST;","DESTROYED;","\n","DIGIT:", #0x0a
"POST:","ALRM:","UE:","ASK:",


"QRA","QRB","QRC","QRD", #0x10 - 0x1f
"QRE","QRL","QRN","QRU",
"QRV","QSA","QRT","QRM",
"QRU","QAK","QBD","QJC",

" ","!","\"","#", #0x20 - 0x2f
"$","%","&","'",
"(",")","*","+",
",","-",".","/",

"0","1","2","3", #0x30 - 0x3b
"4","5","6","7",
"8","9",":",";",

"<","=",">","?", #0x3c - 0x3f

"@","A","B","C", #0x40 - 0x5b
"D","E","F","G",
"H","I","J","K",
"L","M","N","O",
"P","Q","R","S",
"T","U","V","W",
"X","Y","Z","[",


#0x5b - 0x5f
"\\","]","^","_", #'_' is symbol

#0x60 - 0x7f
"`","a","b","c",
"d","e","f","g",
"h","i","j","k",
"l","m","n","o",
"p","q","r","s",
"t","u","v","w",
"x","y","z","{",
"|","}","~","_",

"QTC","QTB","QTP","QTT", #0x80
"QTS","QTD","QTA","_",
"QLA","QLB","QLC","QLD", #0x88
"_","_","_","_",

"QUA","QUB","QUC","QUN", #0x90
"QUM","QUR","_","_",
"QMA","QMB","QMC","QMD", #0x98
"QME","QMF","QMS","QMH",

)
def decode(s):
    w = s.split(" ")
    s = ""
    j=""
    for i in w:
        try:
            if(j=="0b"):
                s+=i.replace("0x","")+" "
            else:
                s+=MEM[int(
                   i.replace("0x","")
                   ,16)]
        except:
            s+="_"
        j=i
    return s

def encode(s):
    w = s.split(" ")
    s=""
    for i in w:
        if "0x" in i:
            s+= i + " "
            continue
        try:
            i=i.upper()
            s+= str(hex(MEM.index(i))) + " "
        except:
            for j in i:
                s+= str(hex(MEM.index(j))) + " "
    return s


print(decode("48 65 6c 6c 6f 57 6f 72 6c 64 21"))

print("__________\n")
print(decode("0d 1d 0a 13 20 0b 33 0b 33"))

print("__________\n")
a = encode("ASK: QRL")
print(a)
print(decode(a))
print("__________\n")
b = encode("QRL TRUE;")
print(b)
print(decode(b))

#00 00 00 00 00 00 00 00 00 00 00