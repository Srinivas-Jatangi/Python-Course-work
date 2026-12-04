#match search findall finditer fullmatch split sub

import re
'''
pattern = r'[a-z]'
text = 'codegnan'

res = re.match(pattern,text)

print("Pattern Found" if res else "Pattern not found")
print(res.group() if res else "Pattern not found")#different methods instead of pattern found we can use the res.group or res.start
print(res.start() if res else "Pattern not found")
'''
'''
pattern = r'[0-9]'
text = 'code876rgnan'
res = re.search(pattern,text)
print(res.group() if res else "Pattern not found")
'''
'''
#fullmatch
pattern = r'[0-9]{10}'
text = '9876543210'
res = re.fullmatch(pattern,text)
print(res.group() if res else "Pattern not found")
'''
'''
pattern = r'[0-9]'
pattern = r'[0-9]{2}'
pattern= r'[a-z]'
text = 'mysql 7689 python 56 java 55 &&'
res = re.findall(pattern,text)
print(res)
'''

'''
pattern = r'[0-9]{2}'
text = 'mysql 7689 python 56 java 55 &&'
res = re.finditer(pattern,text)
for i in res:
    print(i.group(),i.start())
    '''
'''
pattern = r'[0-9]'
text = 'my7 sql 7689 py9 th7 on 56 j8ava 55 &&'
res = re.split(pattern,text)
print(res)
'''
'''

pattern = r'[0-9]'
text = 'my7 sql 7689 py9 th7 on 56 j8ava 55 &&'
res = re.sub(pattern,'*' ,text)
print(res)
'''

'''
pattern = r'h.t'
text = 'hip hot h2t hol hit hat happp hayy hey hi'
# '.' means in place of . we can write anything
res = re.findall(pattern,text)

print(res)
'''
'''
pattern = r'^[a-z]'
text = 'hip hot h2t hol hit hat happp hayy hey hi'
res = re.findall(pattern,text)
#'^' is used for the name is starting with or not
print(res)
'''
'''
#'$' is used for ending
pattern = r'[a-z]$'
text = 'hip hot h2t hol hit hat happp hayy hey hi'
res = re.findall(pattern,text)

print(res)
'''
'''
#'*' is used for to check the starting with a and next one is optional
pattern = r'ab*'
text = 'a ab abbb abbbbbb abd ac aca ac abc'
res = re.findall(pattern,text)

print(res)
'''
'''

pattern = r'ab+'
text = 'a ab abbb abbbbbb abd ac aca ac abc'
res = re.findall(pattern,text)

print(res)
'''
'''
#'?' is only zero or one
pattern = r'ab?'
text = 'a ab abbb abbbbbb abd ac aca ac abc'
res = re.findall(pattern,text)

print(res)
'''

#'|' is used for 0 or 1 neither this or that
pattern = r'0|1'
text = '354565 684 486 5662 0131 '
res = re.findall(pattern,text)

print(res)