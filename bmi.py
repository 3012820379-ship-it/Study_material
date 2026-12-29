height=float(input("please enter your height in metres:" ))
weight=float(input("please enter your weight in kilograms:" ))
bmi=weight/(height**2)
print(f"Your BMI is;{bmi:.1f}") #bmi:.1f指的是格式化输出，保留一位小数
if bmi<18.5:
    advice="underweight"
elif bmi>=18.5 and bmi<24:
    advice="normal"
elif bmi>=24 and bmi<28:
    advice="overweight"
else:
    advice="obese"
print(f"your BMI is{bmi:.1f} , it means you are{advice}.")