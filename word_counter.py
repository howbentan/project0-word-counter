with open("sample.txt", encoding="utf-8") as f:
    text = f.read()
    print(text)
words = text.split()
count = len(words)
print(f"Word Count: {count}")
