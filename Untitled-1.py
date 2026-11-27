def minmax(data):
    smallest = data[0]
    largest = data[0]
    for value in data:
        if value < smallest:
            smallest = value
        if value > largest :
            largest = value
    return smallest, largest

temps = [12.5, 9.0, 17.25, 14.0]
coldest, hottest = minmax(temps)
print(coldest, hottest)