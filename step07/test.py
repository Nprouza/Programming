text = input('enter some text: ')

count = 0
for i in text:
    if i == 'j':
        count = count + 1
print(f'th letter j appears {count} times')