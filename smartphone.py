# smartphone.py

# Base Class
class Smartphone:
    def __init__(self, brand, model, storage, battery_life):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery_life = battery_life

    def make_call(self, number):
        return f"📞 Calling {number} from {self.model}..."

    def charge(self):
        return f"🔋 {self.model} is charging..."

    def __str__(self):
        return f"{self.brand} {self.model} | {self.storage}GB | Battery: {self.battery_life}mAh"


# Derived Class (Inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery_life, gpu):
        super().__init__(brand, model, storage, battery_life)
        self.gpu = gpu

    def play_game(self, game):
        return f"🎮 Playing {game} on {self.model} with {self.gpu} GPU!"

    # Polymorphism (overriding)
    def charge(self):
        return f"⚡ {self.model} supports fast charging!"


# Example usage
if __name__ == "__main__":
    phone1 = Smartphone("Apple", "iPhone 15", 256, 3200)
    phone2 = GamingPhone("Asus", "ROG Phone 7", 512, 6000, "Adreno 740")

    print(phone1)
    print(phone1.make_call("08131777777"))
    print(phone1.charge())

    print("\n", phone2)
    print(phone2.play_game("Call of Duty Mobile"))
    print(phone2.charge())
