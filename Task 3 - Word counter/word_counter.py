try:
    # Open the text file
    with open("sample.txt", "r") as file:
        content = file.read()

    # Count the words
    words = content.split()
    word_count = len(words)

    print("===== Word Counter =====")
    print("Total number of words:", word_count)

except FileNotFoundError:
    print("Error: The file 'sample.txt' was not found.")