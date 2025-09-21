total_cost = int(input("Введите общую стоимость часов: "))
silver_count = 96
silver_price = 48
gold_count = silver_count // 16
silver_total = silver_count * silver_price
gold_price = (total_cost - silver_total) // gold_count
print(gold_price)