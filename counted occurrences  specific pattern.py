def count_pattern(text, pattern):
    count = text.count(pattern)
    print("Occurrences:", count)

text = input("Enter a string: ")
pattern = input("Enter pattern: ")

count_pattern(text, pattern)
