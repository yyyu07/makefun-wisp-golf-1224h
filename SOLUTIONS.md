# Wisp Open solutions — golden-panda-18-8745

Byte counts are exact UTF-8 bytes of each program below
(also in `solutions/<slug>.wisp`, no trailing newline).
Written to the published Wisp specification; not yet run by
the official judge, so each hole's assumed input/output is stated.

## Hole 1 · sum — Add what you can · 96 bytes (par 170)

Assumed task: Read lines until EOF; print the sum of the lines that are integers, skipping the rest.

```wisp
var s=0
while true{let l=read_line()catch _{break}
s=s+unwrap_or(parse_int(trim(l)),0)}
print(s)
```

## Hole 2 · fizz — Fizz by the rules · 165 bytes (par 234)

Assumed task: Read n; print 1..n, one per line, with Fizz/Buzz/FizzBuzz for multiples of 3/5/15.

```wisp
let n=unwrap_or(parse_int(trim(unwrap_or(read_line(),""))),0)
for i in range(1,n+1){print(if i%15==0{"FizzBuzz"}else if i%3==0{"Fizz"}else if i%5==0{"Buzz"}else{i})}
```

## Hole 3 · letters — Letter count · 130 bytes (par 227)

Assumed task: Read lines until EOF; print how many letters (a-z, A-Z) they contain in total.

```wisp
var c=0
while true{let l=read_line()catch _{break}
for ch in l{if (ch>="a" and ch<="z") or (ch>="A" and ch<="Z"){c=c+1}}}
print(c)
```

**Total: 391 bytes over 3 holes (par 631, 240 under par).**
