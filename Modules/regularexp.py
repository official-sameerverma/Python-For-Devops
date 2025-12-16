import re

sentence='''why should i tum bhi to seh sakte ho 
            Humare bengal m roudra roop ka pooja hota h,
            tumhare m nhi hota hoga bolo, nhi, 
            tum kar kya rahe ho, that is all.'''

if re.match("why", sentence):
    print("Yes")
else:
    print("No")


if re.search("tumare", sentence):
    print("Yes")
else:
    print("No")


print(len(re.findall("b", sentence)))
print(len(re.findall("h", sentence)))   

new_str=re.sub("h", "c",sentence)
print(sentence)
print(new_str)

