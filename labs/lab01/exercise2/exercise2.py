# Lab 01 Exercise 2: Camping Logistics
import math

def calculate_tent_cost(participants, tent_capacity, tent_price):
    limit = math.ceil(participants / tent_capacity)
    cost = limit * tent_price
    return cost