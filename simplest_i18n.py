en_us = {}
se_la = {}

print("ORIGINAL (STOP WITH OK):")
while True:
    entry = input()
    if(entry == "OK" or entry == "}"):
        break
    if(entry != "" and entry != "{"):
        e1, e2 = entry.split(":")
        en_us[e1.replace(" ","")] = e2
print("---------------------")


print("SECOND LANG (STOP WITH OK)")
while True:
    entry = input()
    if(entry == "OK" or entry == "}"):
        break
    if(entry != "" and entry != "{"):
        e1, e2 = entry.split(":")
        se_la[e1.replace(" ","")] = e2
print("---------------------")

en_keys = list(en_us.keys())
for i in range(len(en_keys)):
    k = en_keys[i]
    if(not k in se_la):
        se_la[k] = " [!TRANSLATE!]"+en_us[k]
print("{")

se_keys = list(se_la.keys())
se_keys.sort()
lw = se_keys[0].split(".")[1]
for i in range(len(en_keys)):
    k = en_keys[i]
    w = se_la[k]
    if(k.split(".")[1] != lw):
        print("\n")
    lw = k.split(".")[1]
    print(f"{k}:{w}")
print("}")
