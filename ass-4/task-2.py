data = input("Enter some text to write in your file ")
with open('output.txt', 'w') as file:
    file.write(data + "\n")
    print("Your file has been written successfully")

addition_data = input("Enter other text to append to your file ")
with open('output.txt', 'a') as file:
    file.write(addition_data + "\n")
    print("Your file has been appended successfully")

print("\nFinal content of file")
with open('output.txt', 'r') as file:
   for line in file:
       print(line.strip())