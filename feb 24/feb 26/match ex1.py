import re
text="Python is programming language"
regex=r"Python"
data=re.match(regex,text)
print(data)