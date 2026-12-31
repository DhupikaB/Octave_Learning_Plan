#program that prompts the user for a str of text and then outputs that same text but with all vowels (A, E, I, O, and U) omitted, whether inputted in uppercase or lowercase.
def twttr():
    text = input("Input: ")
    vowels = "aeiouAEIOU"
    output = ""
    
    for char in text:
        if char not in vowels:
            output += char
            
    print(f"Output: {output}")

twttr()