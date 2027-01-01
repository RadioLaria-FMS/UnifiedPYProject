from save import save_output

sentence = input("Enter a sentence: ")
words = sentence.split()
print(f"Number of words: {len(words)}")
save_output(f"Number of words: {len(words)}")