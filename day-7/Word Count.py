
text = input()

count = 0
in_word = False

for i in text:
    if i != ' ' and i != '\t':
        if in_word == False:
            count += 1
            in_word = True
    else:
        in_word = False

print(count)
