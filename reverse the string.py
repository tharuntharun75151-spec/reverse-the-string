def reverseword(s):
    s=s.split()
    out=[ ]
    for i in range(len(s)):
        out.append(s.pop())
    return " ".join(out)
s=input("enter the string : ") 
print(reverseword(s))

        