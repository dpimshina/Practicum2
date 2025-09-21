area = 10000 #в метрах
rain_level = 0.01 #в метрах
volume_rain = (area * rain_level) #в кубометрах
volume_liters = volume_rain * 1000 #перевели в литры
print(volume_liters)