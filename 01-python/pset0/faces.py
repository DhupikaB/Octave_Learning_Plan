# Making Faces: convert smiley faces to emojis and return the user's string with emojis
def convert(text):
    text = text.replace(":)", "🙂")
    text = text.replace(":(", "🙁")
    return text


def main():
    user_input = input()
    result = convert(user_input)
    print(result)


main()