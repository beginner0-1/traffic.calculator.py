# Traffic Density Analyzer

roadA = int(input("Enter number of vehicles on Road A: "))
roadB = int(input("Enter number of vehicles on Road B: "))
roadC = int(input("Enter number of vehicles on Road C: "))

roads = {
    "Road A": roadA,
    "Road B": roadB,
    "Road C": roadC
}

# Finding least traffic road
best_route = min(roads, key=roads.get)

print("\nTraffic Data:")
for road in roads:
    print(road, ":", roads[road], "vehicles")

print("\nBest route for ambulance is:", best_route)