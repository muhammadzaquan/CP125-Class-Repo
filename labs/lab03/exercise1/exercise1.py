# Lab 03 Exercise 1: Pixel Brightness Checker
def count_bright_spots(pixel):
    bright_spot = 0
    for i in range(1, len(pixel) - 1):
        if pixel[i - 1] < pixel[i] and pixel[i + 1] < pixel[i]:
            bright_spot += 1
    return bright_spot