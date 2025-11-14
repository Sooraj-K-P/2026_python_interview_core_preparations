def reverse(s):
    showing = []
    for item in str(s):
        showing = [item] + showing
    return "".join(showing)
    
    
text = 1234
print(reverse(text))
