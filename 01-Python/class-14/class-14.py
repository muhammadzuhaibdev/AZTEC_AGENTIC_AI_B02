''
""
''''''
f''

# string.method_name()

userName = "MuhammadZuhaib78"


print(userName.endswith('b'))
print(userName.startswith('M'))
print(userName.isspace())
print(userName.isalnum())
print(userName.isdigit())
print(userName.isalpha())
print("Zuhaib" in userName)

word_list = ["apple", "banana", "orange"]
print("/".join(word_list))
print(userName.split("-"))
print(userName.replace('Zuhaib', "Hamza"))
print(userName.count('Zuhaib'))
print(userName.index('Zuhaib'))
print(userName.find('Zuhaib'))
print(userName.rstrip())
print(userName.lstrip())
print(userName.strip())
print(userName[0:12:4])
print(userName[5:len(userName)])
userName = "Muhammad" * 4
userName = "Muhammad" + "Zuhaib"
userName = str(65768)
print(len(userName))
print(userName.upper())
print(userName.lower())
print(userName.capitalize())
print(userName.title())
