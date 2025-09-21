weight = float(input("Ваш вес в фунтах: "))
height = float(input("Ваш рост в дюймах: "))
bmi = (weight / (height ** 2)) * 703
bmi_rounded = round(bmi, 2)
print(f"Ваш индекс массы тела (ИМТ): {bmi_rounded}")