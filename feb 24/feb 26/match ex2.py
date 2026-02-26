import re
text="Python is programming language"
regex=r"is"
data=re.match(regex,text)
print(data)