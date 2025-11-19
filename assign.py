class Food:
    def __init__(self, name, calories):
        self.name = name
        self.calories = calories

    def print_info(self):
        print(f"Name: {self.name}, Calories: {self.calories}")


class Fruit(Food):
    def __init__(self, name, calories, is_sweet):
        super().__init__(name, calories)
        self.is_sweet = is_sweet

    def print_info(self):
        super().print_info()
        print(f"Sweet: {'Yes' if self.is_sweet else 'No'}")


class Vegetable(Food):
    def __init__(self, name, calories, is_leafy):
        super().__init__(name, calories)
        self.is_leafy = is_leafy

    def print_info(self):
        super().print_info()
        print(f"Leafy: {'Yes' if self.is_leafy else 'No'}")


class Store:
    def __init__(self):
        self.inventory = {}

    def add_product(self, food_obj):
        self.inventory[food_obj.name.lower()] = food_obj

    def show_inventory(self):
        for item in self.inventory.values():
            item.print_info()
            print("-")

    def buy(self, product_name):
        name = product_name.lower()
        if name in self.inventory:
            return self.inventory[name]
        else:
            return None

class Smoothie:
    def __init__(self, name, ingredients):
        self.name = name
        self.ingredients = ingredients

    def print_info(self):
        total_calories = 0
        for item in self.ingredients:
            total_calories += item.calories
        print(f"Smoothie Name: {self.name}")
        print(f"Total Calories: {total_calories}")
        print("Contains:", ", ".join([item.name for item in self.ingredients]))


def main():
    alepa = Store()
    b1 = Fruit("Banana", 105, True)
    b2 = Fruit("Apple", 95, True)
    b3 = Fruit("Lemon", 17, False)
    v1 = Vegetable("Spinach", 23, True)
    v2 = Vegetable("Carrot", 41, False)
    alepa.add_product(b1)
    alepa.add_product(b2)
    alepa.add_product(b3)
    alepa.add_product(v1)
    alepa.add_product(v2)
    alepa.show_inventory()
    basket = []
    print("\nDo you wanted to make a smoothie")
    print("When finished type 'Done'")

    while True:
        user_input = input("What do you want to add? ")
        if user_input.lower() == "done":
            break
        item = alepa.buy(user_input)
        if item:
            print(f"Added {item.name} to smoothie machine")
            basket.append(item)
        else:
            print("Sorry, we don't have that item.")
    if len(basket) > 0:
        my_smoothie = Smoothie("Super Detox", basket)
        my_smoothie.print_info()
    else:
        print("You didn't buy anything!")

if __name__ == "__main__":
    main()