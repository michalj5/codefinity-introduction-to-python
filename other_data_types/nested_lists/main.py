tomatoes = "tomatoes"
potatoes = "potatoes"
onions = "onions"
carrots = "carrots"
cucumbers = "cucumbers"
vegetables = [tomatoes, potatoes, onions]
vegetables.remove(onions)
vegetables.append(carrots)
vegetables.append(cucumbers)
vegetables.sort()
print("Updated Vegetable Inventory: ", vegetables)
if("carrots" in vegetables):
    print("Carrots are already in the list.")
if("cucumbers" in vegetables):
    print("Cucumbers are already in the list.")