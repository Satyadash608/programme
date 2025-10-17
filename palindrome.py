#without builtin function
def is_pallindrome(string):
    reversed_string = ""
    index = len(string) - 1
    while(index >= 0):
        reversed_string = reversed_string + string[index]
        index = index - 1
    is_same = (string == reversed_string)
    return is_same
input_string = (input("enter the string"))
if is_pallindrome(input_string):
    print("it is pallindrome")
else:
    print("it is not pallindrome")     
