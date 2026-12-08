# Lab 03 Exercise 4: Weather Trend Analyzer
def has_warming_trend(temps):
    increasing = 0
    for i in range(len(temps) - 1):
        if temps[i] < temps[i+1]:
            increasing += 1
        elif temps[i] > temps[i+1]:
            increasing = 0

        if increasing == 2:
            return True
    return False