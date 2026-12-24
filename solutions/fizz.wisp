let n=unwrap_or(parse_int(trim(unwrap_or(read_line(),""))),0)
for i in range(1,n+1){print(if i%15==0{"FizzBuzz"}else if i%3==0{"Fizz"}else if i%5==0{"Buzz"}else{i})}