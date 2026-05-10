#perform various operations on a file
#open a file in write mode
file = open("example.txt", "w")
#write some text to the file
file.write("Hello, this is an example file.\n")
file.write("We are performing various operations on this file.\n")
#close the file
file.close()
#open the file in read mode
file = open("example.txt", "r")
#read the contents of the file
contents = file.read()
print("Contents of the file:")
print(contents)
#close the file
file.close()
#open the file in append mode
file = open("example.txt", "a")
#append some more text to the file
file.write("This line is appended to the file.\n")
#close the file
file.close()
#open the file in read mode again
file = open("example.txt", "r")
#read the updated contents of the file
updated_contents = file.read()
print("Updated contents of the file:")
print(updated_contents)
#close the file
file.close()
#open the file in write mode to overwrite the contents
file = open("example.txt", "w")
#overwrite the file with new text
file.write("This file has been overwritten with new content.\n")
#close the file
file.close()
#open the file in read mode to see the overwritten content
file = open("example.txt", "r")
#read the overwritten contents of the file
overwritten_contents = file.read()
print("Overwritten contents of the file:")
print(overwritten_contents)
#close the file
file.close()
