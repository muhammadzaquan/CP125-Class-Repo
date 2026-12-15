# Lab 04 Exercise 1: Above the Class Average
def count_above_average(mark):
    if len(mark) <= 1:
        return 0

    average = sum(mark) / len(mark)
    above_avg = []

    for item in mark:
        if item > average:
            above_avg.append(item)

    return len(above_avg)