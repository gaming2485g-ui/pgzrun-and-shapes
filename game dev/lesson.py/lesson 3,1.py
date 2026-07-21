def gl(words):
    groups = {}
    for word in words:
        length = len(word)
        if length not in groups:
            groups[length] = []
            groups[length].append(word)

    if choice == "1":
        print(groups)
    elif choice == "2":
        print(length)
choice = input("1 or 2")
words = input("Enter words separated by spaces: ").split()
gl(words)

