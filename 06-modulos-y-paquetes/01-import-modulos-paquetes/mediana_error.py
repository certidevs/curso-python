import statistics

print("Origen:", statistics.__file__)
print("Tiene median:", hasattr(statistics, "median"))
print(statistics.median([10, 20, 30]))
