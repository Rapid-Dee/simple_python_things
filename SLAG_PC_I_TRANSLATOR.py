memory = (
"Ok'", #0x00
"Accepted'",
"Found'",
"Gone'",
"Bad request'",
"Not found'",
"Bad gateway'",
"Timeout'", #0x07
"_","_", #not used
"And(&)", #0x0a
"Say:",
"Post",
"_",
"Unknown:",
"Emoticon:", #0x0f

"+","-","=","*", #0x10 - 0x1f
"/","<",">","(",
")","?","!","^",
"%","&","."," ",

"_",
"A","B","C","D", #0x21
"E","F","G","H",
"I","J","K","L",
"M","N","O","P",
"Q","R","S","T", #0x31
"U","V","W","X",
"Y","Z","_","_",
"_","_","_",

"0","1","2","3", #0x40
"4","5","6","7",
"8","9","0","_",
"_","_","_","_",

"QRA","QRB","QRC","QRD", #0x50
"QRE","QRL","QRN","QRU",
"QRV","QSA","QRT","QRM",
"QRU","QAK","QBD","QJC",

"QTC","QTB","QTP","QTT", #0x60
"QTS","QTD","QTA","_",
"QLA","QLB","QLC","QLD" #0x68
"_","_","_","_",

"QUA","QUB","QUC","QUN", #0x70
"QUM","QUR","_","_",
"QMA","QMB","QMC","QMD", #0x78
"QME","QMF","QMS","QMH",
)

def translate(s):
    w = s.split(" ")
    s = ""
    for i in w:
        try:
            s+=memory[int(
               i.replace("0x","")
               ,16)]
        except:
            s+="_"
    print(s)
translate("d] 0x28 0x25 0x2c 0x2c 0x2f")