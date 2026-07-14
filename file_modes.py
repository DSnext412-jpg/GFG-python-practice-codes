with open('example.txt', 'r') as file:
    content = file.read()




with open('example.txt', 'w') as file:
    file.write('Hello, world!')




with open('example.txt', 'a') as file:
    file.write('\nThis is a new line.')




with open('image.png', 'rb') as file:
    data = file.read()




with open('example.txt', 'r+') as file:
    content = file.read()
    file.write('\nThis is a new line.')



with open('example.txt', 'w+') as file:
    file.write('Hello, world!')
    file.seek(0)
    content = file.read()
