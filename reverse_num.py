num = input("enter one 4 digit number that u want to reverse")
reverse_num = ""
index = len(num) - 1
while(index >= 0):
    reverse_num = reverse_num + num[index]
    index = index - 1
print(f"the reverse number is{reverse_num}")   