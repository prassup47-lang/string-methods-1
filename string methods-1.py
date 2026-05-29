Python 3.11.5 (tags/v3.11.5:cce6ba9, Aug 24 2023, 14:38:34) [MSC v.1936 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#string methods
#len()
a="harika"
len(a)
6
b="python full stack
SyntaxError: incomplete input
b="python full stack"
len(b)
17
c=""
d=" "
len(c)
0
len(d)
1
#count
a="twinkle twinkle little star"
count(a)
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
#in this method we have to add the veariable because it is a built in methods not a functions
a.count("twinkle")
2
a.count("k")
2
a.count("t")
5
a.count(" ")
3
a.count()
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    a.count()
TypeError: count() takes at least 1 argument (0 given)
#find a string
a="python"
a[2]
't'
a.find("0")
-1
a.find("o")
4
b="hello"
b.find("l")
2
>>> b[2:4]
'll'
>>> b.find("hello")
0
>>> #escape sequences
>>> #\n->new line
>>> #\t->tab space(means 4-8 spaces in between)
>>> a="name\mobileno\mailid"
>>> print(a)
name\mobileno\mailid
>>> a="name\nmobileno\tmailid"
>>> print(a)
name
mobileno	mailid
>>> a="name:harika\nmobileno:9959674323\tmailid:harika@codegnan.com"
>>> print(a)
name:harika
mobileno:9959674323	mailid:harika@codegnan.com
>>> a="name\nmobileno\t\tmailid"
>>> print(a)
name
mobileno		mailid
>>> #replace()
>>> a="wait until you succeed"
>>> a.replace("wait","work")
'work until you succeed'
>>> b="wait wait until you succeed"
>>> a.replace("wait","work")
'work until you succeed'
>>> b.replace("wait","work")
'work work until you succeed'
>>> b.replace("wait","work",1)
'work wait until you succeed'
>>> a
'wait until you succeed'
>>> #strip()
>>> #they have two types
>>> #lstrip(),rstrip()
>>> a="  harika  "
>>> a.strip()
'harika'
>>> a.lstrip()
'harika  '
>>> a.rstrip()
'  harika'
