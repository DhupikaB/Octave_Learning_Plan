#implement a program that prompts the user for a vanity plate and then output Valid if meets all of the requirements or Invalid if it does not. Assume that any letters in the user’s input will be uppercase. Structure your program per the below, wherein is_valid returns True if s meets all requirements and False if it does not. Assume that s will be a str. You’re welcome to implement additional functions for is_valid to call (e.g., one function per requirement).
def is_valid(s):
    # Check length requirement
    if len(s) < 2 or len(s) > 6:
        return False
    
    # Check first two characters are letters
    if not (s[0].isalpha() and s[1].isalpha()):
        return False
    
    # Check for numbers in the middle or end
    for i in range(2, len(s)):
        if s[i].isdigit():
            # If a number is found, ensure all subsequent characters are digits
            for char in s[i:]:
                if not char.isdigit():
                    return False
            break
    
    # Check for leading zeros in numbers
    for char in s:
        if char.isdigit():
            if char == '0' :
                return False
            break

    #check not alphanumeric
    for i in range(2, len(s)):
        if not s[i].isalnum():
            return False
    
    return True

def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")
main()