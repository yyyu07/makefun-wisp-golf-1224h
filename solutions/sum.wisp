var s=0
while true{let l=read_line()catch _{break}
s=s+unwrap_or(parse_int(trim(l)),0)}
print(s)