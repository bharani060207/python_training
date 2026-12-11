paragraph = input().lower()
word = input().strip().lower()

count = 0
current_word = ""

for ch in paragraph:
    if ch.isalnum():
        current_word += ch
    else:
        if current_word == word and word != "":
            count += 1
        current_word = ""

if current_word == word and word != "":
    count += 1

if count > 0:
    print("Found: Yes")
else:
    print("Found: No")

print("Occurrences:", count)