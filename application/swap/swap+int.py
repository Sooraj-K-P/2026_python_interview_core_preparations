text = 'Hello World 123'

result = ""
for ch in text:
    if ch.isalpha():
        result += ch.swapcase()
    elif ch.isdigit():
        result += str(int(ch) + 1)
    else:
        result += ch

print(result)

