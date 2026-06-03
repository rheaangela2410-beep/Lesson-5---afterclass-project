temp = float(input("Enter the temperature in °C: "))
if temp >= 20 and temp <= 30:
    print("Suitable for wearing light and soft clothes.")
elif temp < 20:
    print("It is cold. Wear a jacket or pullover.")
else:
    print("It is very warm. Wear light clothes and stay hydrated.")