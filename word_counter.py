# Word Counter in Text File using try-except
def word_counter(filename):
    try:
        with open(filename, "r") as file:
            text = file.read()
            words = text.split()
            print(f"Total words in '{filename}': {len(words)}")
    except FileNotFoundError:
        print(f"File '{filename}' not found!")
    except Exception as e:
        print("An error occurred:", e)

filename = input("Enter filename: ")
word_counter(filename)
