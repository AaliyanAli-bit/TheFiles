new_file = open('New_File.txt',  'x')
new_file.close()

import os
print("Checking if homework_file exists or not.....")
if os.path.exists("homework_file.txt"):
    os.remove("homework_file.txt")
else:
    print("The file does not exist")

homework_file = open("homework_file.txt", "w")
homework_file.write("Hi! I am Pengu and I am 5 years old now!")
homework_file.close()

os.remove('CodingalAndLagnidoc.txt')

os.rmdir('TheFiles')