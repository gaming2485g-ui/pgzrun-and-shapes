def chf(s):
    f={}

    for ch in s:
        if ch!="":
            if ch in f:
                f[ch]=+1
            else:
                f[ch]=1
    return f
s = input("Enter a string: ")
chf(s)