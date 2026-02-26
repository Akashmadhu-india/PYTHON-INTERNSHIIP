import re
text="Python is super super programming language"
regex=r"py"
data=re.search(regex,text,re.IGNORECASE)
print(data)