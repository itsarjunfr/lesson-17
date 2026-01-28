startpos = int(input('Enter starting number: '))
endpos = int(input('Enter final number: '))
for i in range(startpos, endpos+1):
    if i%20==0 and i>=20:
        print('Twist')
    elif i%15==0:
        pass
    elif i%5==0:
        print('Fizz')
    elif i%3==0:
        print('Buzz')
    else:
        print(i)