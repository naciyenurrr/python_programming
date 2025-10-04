import re

text= "ABC 123 XYZ 456 @&% 2 34"

pattern = r"\d+" #"\d{3,5}" : min 3 max 5 basamaklı 

matches= re.finditer(pattern,text)

for match in matches:
    print(match.group()) #sadece sayıları döndürmemizi sağlar.

print(matches)