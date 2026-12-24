var c=0
while true{let l=read_line()catch _{break}
for ch in l{if (ch>="a" and ch<="z") or (ch>="A" and ch<="Z"){c=c+1}}}
print(c)