str1="hello"
str2='world!'
str3='''
This is 
sameer verma
yoy yo
'''


print(str3)
print(f"{str1} {str2}")

greeting=str1+" "+str2
print(greeting)

print((str1+ '')*4)

print(greeting[0:5])
print(greeting[-6:0])

print("Length: ", len(greeting))

print(f"Uppercase: {greeting.upper()}")
print(f"Lowercase: {greeting.upper()}")

print("Replace: ", str1.replace("h","w"))

statement="my nane is sameer verma and i am a king of the world."
words=statement.split()
print(words)
print('-'.join(words))


print('Python'.endswith('on'))
print('python'.startswith('py'))