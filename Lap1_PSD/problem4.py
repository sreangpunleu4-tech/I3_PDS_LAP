# Part B — a safe converter
def safe_int(text):
    """Turn text into an int; return None when it is not a number."""
    text = text.strip()               #cut the space by using function (strip)
    if text.lstrip("-").isdigit():    # "42" or "-42"  lstrip()យកសញ្ញាដកនៅខាងឆ្វេង isdigit()check number
        return int(text)              #change the text to interger
    try:                              #ចាប់​ error if it error jenh ey pseng jg tv
        return int(float(text))       # "3.9" -> 3  បើជាចំនួនទសភាគវាចេញ​ ចំនួនគត់
    except ValueError:                #បើមានតម្លៃ error វាត្រូវបានចាប់ 
        return None                   # "abc", "", "12a"​​ print None
    
for sample in ["42", " -8 ", "3.9", "abc", ""]:
    print(repr(sample), "->", safe_int(sample))     #repr() យកតម្លៃដើម
