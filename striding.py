Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a="data science"
a[::]
'data science'
a[::1]
'data science'
a[::2]
'dt cec'
b="machine learning"
a[::2]
'dt cec'
>>> b[::2]
'mcielann'
>>> c="cloud computing"
>>> c[::4]
'cdmi'
>>> c[::3]
'cucpi'
>>> c[::6]
'cci'
>>> c[3:6]
'ud '
>>> c[:9]
'cloud com'
>>> c[7:]
'omputing'
>>>  d="machine learning"
...  
SyntaxError: unexpected indent
>>> d="machine learning"
>>> d[1:10:3]
'ai '
>>> d[2:14:4]
'cea'
>>> d[3:15:5]
'hli'
>>> d[1:12:2]
'ahn er'
>>> #negative striding
>>> a="python course"
>>> a[-1:-6:-2]
'ero'
>>> a[-1:-11:-4]
'eoo'
>>> a[-3:-13:-5]
'rn'
>>> a[-5:-12:-6]
'ot'
>>> a[-2:-9:-1]
'sruoc n'
>>> a[-6:-13:-6]
'cy'
>>> a[-6:-13:-3]
'coy'
>>> a[-4:-12:-6]
'uh'
