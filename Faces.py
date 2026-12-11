def converter(text):
    text = text.replace(":)", "🙂")
    text = text.replace(":(", "😕")
    return text

def main():
    Text = input("How are you? ")
    updatedText = converter(Text)
    print(updatedText)
main()