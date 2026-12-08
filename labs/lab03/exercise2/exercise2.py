# Lab 03 Exercise 2: Subway Station Hop Counter
def find_station(station, name):
    for i in range(len(station)):
        if station[i] == name:
            return i
    return -1

def count_stops(station, start_station, end_station):
    start = find_station(station, start_station)
    end = find_station(station, end_station)

    if start == -1 or end == -1:
        return -1
    return (end - start)
