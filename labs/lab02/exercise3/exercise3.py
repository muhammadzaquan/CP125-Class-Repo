
def get_rate_per_kg(destination):
    if destination == 'Domestic':
        rate = 5
    if destination == 'International':
        rate = 15
    return rate
    
    pass

def get_express_charge(is_express):
    if is_express == True:
        charge = 10
    else:
        charge = 0
    return charge

    pass

def calculate_shipping_quote(weight, destination, is_express):
    final_quote = (weight * get_rate_per_kg(destination)) + get_express_charge(is_express)
    return final_quote
    # TODO: Implement this function
    pass
