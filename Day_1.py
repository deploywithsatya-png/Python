
# replacement
text = "satya is Cloud engineer"
new_text = text.replace("Cloud", "Devops")
print("Modified text:",new_text)

# replace
text = "Python is awesome"
new_text = text.replace("awesome", "great")
print("Modified text:", new_text)

#split
text = "Python is awesome"
words = text.split()
print("Words:", words)

text = "Satya is Devops/Cloud engineer"
words = text.split()
print("word:" ,words)

# remove search
text = "     satyasai     "
stripped_text = text.strip()
print(stripped_text)



#calculation

a = 5
b = 10
#Addition
result = a + b
print("Addition is ",result)

#subtraction
result1 =a - b
print("subtraction" , result1)

#multiplication
result2 = a * b
print("multiplication is ", result2)

#devide
result3 = a / b
print("Devide is " , result3)

result4 = round(4.65347383, 3)
print("rouded",result4)



num1 = 100
num2 = 200

result11 = num1 // num2
print("integer devision", result11)

result22 = num1 % num2
print("Moduls" , result22)

result33 = abs(-88)
print("absulte value", result33)


# Regex
import re

text = "satya is devops engineer"
pattern = r"devops"
search =re.search(pattern,text)
if search :
    print("pattern found:", search.group())
else:
    print("pattern not found")



import re

text = "satya is devops engineer"
pattern = r"devops"
replacement = "cloud"
new_text = re.sub(pattern, replacement ,text)
print("Modifed text", new_text)



import re

text = "apple,bannan,lemon,organe"
pattern = r","
split_text = re.split(pattern , text)
print("splitted:", split_text)
