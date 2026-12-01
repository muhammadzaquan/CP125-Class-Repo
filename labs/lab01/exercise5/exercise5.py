# Lab 01 Exercise 5: Triangle Checker
def is_valid_triangle(a, b, c):
    triangle_verify = bool((a + b > c) and (a + c > b) and (b + c > a))
    return triangle_verify