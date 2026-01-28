word = input('Enter word: ')
letter = input('Letter to be found in the word: ')
for i in word: 
    if i==letter:
        break
    else:
        print(i)