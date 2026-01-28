print('You have 5 attempts.')
admin = 'Hello.'
x=0
while x<5:
    passwordinp = input('Enter password: ')
    if passwordinp!=admin:
        x=x+1
        print('Password in incorrect. You have', 5-x, 'tries remaining.')
    elif passwordinp==admin:
        print('You are successfully logged in.')
        break
if x>=5:
    print('You are now locked out of your account.')
        