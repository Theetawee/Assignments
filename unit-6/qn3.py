north = {"New York", "Dallas", "Miami"}
south = {"Miami", "Atlanta", "Dallas"}


# Union: All unique delivery cities
all_cities = north.union(south)
print(all_cities)

# Intersection: Cities served by both regions
common_cities = north.intersection(south)
print(common_cities)

# Difference: Cities unique to the North region
north_only = north.difference(south)
print(north_only)
