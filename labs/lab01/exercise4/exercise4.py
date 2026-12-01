# Lab 01 Exercise 4: Dynamic Parking Rate
def get_hourly_rate(vehicle_type, hour):
    if vehicle_type == "Electric":
        price = 2.00
    elif vehicle_type == "Hybrid":
        if hour >= 22 or hour <= 6:
            price = 2.00
        else:
            price = 5.00
    else:
        price = 5.0
    return price