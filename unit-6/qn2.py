shipments = {"SHP101": "Delivered", "SHP102": "In Transit", "SHP103": "Pending"}

# Updating a shipment's status
shipments["SHP103"] = "In Transit"
print("After updating shipment:")
print(shipments)


# Adding a new shipment
shipments["SHP104"] = "Pending"
print("\nAfter adding a new shipment:")
print(shipments)


# Removing a completed shipment
shipments.pop("SHP101")
print("\nAfter removing a completed shipment:")
print(shipments)


# Displaying all shipment IDs
print(shipments.keys())

# Displaying all shipment statuses
print(shipments.values())

# Displaying shipment IDs and their statuses
print(shipments.items())
