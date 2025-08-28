# 🎭 Assignment 2: Interactive Polymorphism Challenge!

print("🎭 === ASSIGNMENT 2: INTERACTIVE POLYMORPHISM CHALLENGE === 🎭\n")
print("Create and control animals and vehicles with the same move() action!")
print("Watch how each class implements move() differently! 🚗✈️🐕🐠\n")

# ============= ANIMAL CLASSES =============

class Animal:
    """Base Animal class."""
    
    def __init__(self, name, species, energy=100):
        self.name = name
        self.species = species
        self.energy = energy
        self.position = "Starting point"
    
    def move(self):
        """Base move method - POLYMORPHISM happens here!"""
        return f"{self.name} the {self.species} is moving!"
    
    def rest(self):
        """Restore energy."""
        self.energy = 100
        return f"😴 {self.name} is resting and restored energy to 100%"
    
    def status(self):
        """Get animal status."""
        return f"{self.name} the {self.species} | Energy: {self.energy}% | Location: {self.position}"


class Dog(Animal):
    """Dog class - moves by RUNNING."""
    
    def __init__(self, name, breed="Mixed"):
        super().__init__(name, "Dog")
        self.breed = breed
        self.tricks_known = []
    
    def move(self):
        """POLYMORPHISM: Dogs move by running!"""
        if self.energy >= 10:
            self.energy -= 10
            self.position = "Running around the park"
            return f"🐕 {self.name} the {self.breed} is running and wagging its tail! Energy: {self.energy}%"
        return f"🐕 {self.name} is too tired to run!"
    
    def learn_trick(self, trick):
        """Dog-specific method."""
        self.tricks_known.append(trick)
        return f"🐕 {self.name} learned '{trick}'! Tricks known: {len(self.tricks_known)}"


class Fish(Animal):
    """Fish class - moves by SWIMMING."""
    
    def __init__(self, name, fish_type="Goldfish"):
        super().__init__(name, "Fish")
        self.fish_type = fish_type
        self.depth = "Surface"
    
    def move(self):
        """POLYMORPHISM: Fish move by swimming!"""
        if self.energy >= 5:
            self.energy -= 5
            self.position = "Swimming in the aquarium"
            return f"🐠 {self.name} the {self.fish_type} is swimming gracefully through the water! Energy: {self.energy}%"
        return f"🐠 {self.name} is floating lazily, too tired to swim!"
    
    def dive(self):
        """Fish-specific method."""
        self.depth = "Deep water"
        return f"🐠 {self.name} dives to the deep water!"


class Bird(Animal):
    """Bird class - moves by FLYING."""
    
    def __init__(self, name, bird_type="Robin"):
        super().__init__(name, "Bird")
        self.bird_type = bird_type
        self.altitude = "Ground"
    
    def move(self):
        """POLYMORPHISM: Birds move by flying!"""
        if self.energy >= 15:
            self.energy -= 15
            self.position = "Soaring in the sky"
            self.altitude = "High in the sky"
            return f"🦅 {self.name} the {self.bird_type} is soaring majestically through the clouds! Energy: {self.energy}%"
        return f"🦅 {self.name} is perched on a branch, too tired to fly!"
    
    def sing(self):
        """Bird-specific method."""
        return f"🦅 {self.name} sings beautifully: Tweet tweet tweet!"


# ============= VEHICLE CLASSES =============

class Vehicle:
    """Base Vehicle class."""
    
    def __init__(self, name, max_speed, fuel=100):
        self.name = name
        self.max_speed = max_speed
        self.fuel = fuel
        self.location = "Garage"
        self.engine_on = False
    
    def move(self):
        """Base move method - POLYMORPHISM happens here!"""
        return f"{self.name} is moving!"
    
    def start_engine(self):
        """Start the engine."""
        if not self.engine_on:
            self.engine_on = True
            return f"🔥 {self.name} engine started!"
        return f"🔥 {self.name} engine is already running!"
    
    def stop_engine(self):
        """Stop the engine."""
        if self.engine_on:
            self.engine_on = False
            return f"😴 {self.name} engine stopped."
        return f"😴 {self.name} engine is already off."
    
    def refuel(self):
        """Refuel the vehicle."""
        self.fuel = 100
        return f"⛽ {self.name} refueled to 100%!"
    
    def status(self):
        """Get vehicle status."""
        engine_status = "ON" if self.engine_on else "OFF"
        return f"{self.name} | Speed: {self.max_speed} mph | Fuel: {self.fuel}% | Engine: {engine_status} | Location: {self.location}"


class Car(Vehicle):
    """Car class - moves by DRIVING."""
    
    def __init__(self, name, max_speed=120):
        super().__init__(name, max_speed)
        self.doors = 4
    
    def move(self):
        """POLYMORPHISM: Cars move by driving!"""
        if self.engine_on and self.fuel >= 10:
            self.fuel -= 10
            self.location = "Highway"
            return f"🚗 {self.name} is driving smoothly on the highway at {self.max_speed} mph! Fuel: {self.fuel}%"
        elif not self.engine_on:
            return f"🚗 {self.name} engine must be started first!"
        else:
            return f"🚗 {self.name} is out of fuel!"
    
    def honk(self):
        """Car-specific method."""
        return f"🚗 {self.name} honks: BEEP BEEP!"


class Plane(Vehicle):
    """Plane class - moves by FLYING."""
    
    def __init__(self, name, max_speed=500):
        super().__init__(name, max_speed)
        self.altitude = 0
    
    def move(self):
        """POLYMORPHISM: Planes move by flying!"""
        if self.engine_on and self.fuel >= 20:
            self.fuel -= 20
            self.location = "Sky"
            self.altitude = 30000
            return f"✈️ {self.name} is flying through the clouds at {self.max_speed} mph and 30,000 feet! Fuel: {self.fuel}%"
        elif not self.engine_on:
            return f"✈️ {self.name} engines must be started first!"
        else:
            return f"✈️ {self.name} is out of fuel!"
    
    def land(self):
        """Plane-specific method."""
        self.location = "Airport"
        self.altitude = 0
        return f"✈️ {self.name} has landed safely at the airport!"


class Motorcycle(Vehicle):
    """Motorcycle class - moves by RIDING."""
    
    def __init__(self, name, max_speed=180):
        super().__init__(name, max_speed)
    
    def move(self):
        """POLYMORPHISM: Motorcycles move by riding!"""
        if self.engine_on and self.fuel >= 8:
            self.fuel -= 8
            self.location = "Winding road"
            return f"🏍️ {self.name} is speeding down the winding road at {self.max_speed} mph with wind rushing by! Fuel: {self.fuel}%"
        elif not self.engine_on:
            return f"🏍️ {self.name} engine must be started first!"
        else:
            return f"🏍️ {self.name} is out of fuel!"
    
    def wheelie(self):
        """Motorcycle-specific method."""
        return f"🏍️ {self.name} pops a wheelie! VROOOOM!"


# ============= INTERACTIVE FUNCTIONS =============

def create_animal():
    """Interactive animal creation."""
    print("\n=== CREATE AN ANIMAL ===")
    print("1. Dog 🐕")
    print("2. Fish 🐠") 
    print("3. Bird 🦅")
    
    choice = input("Choose animal (1-3): ").strip()
    name = input("Animal name: ").strip() or "Buddy"
    
    if choice == "1":
        breed = input("Dog breed: ").strip() or "Mixed"
        return Dog(name, breed)
    elif choice == "2":
        fish_type = input("Fish type: ").strip() or "Goldfish"
        return Fish(name, fish_type)
    elif choice == "3":
        bird_type = input("Bird type: ").strip() or "Robin"
        return Bird(name, bird_type)
    else:
        return Dog(name)


def create_vehicle():
    """Interactive vehicle creation."""
    print("\n=== CREATE A VEHICLE ===")
    print("1. Car 🚗")
    print("2. Plane ✈️")
    print("3. Motorcycle 🏍️")
    
    choice = input("Choose vehicle (1-3): ").strip()
    name = input("Vehicle name: ").strip() or "Vehicle"
    
    try:
        speed = int(input("Max speed (mph): ") or "100")
    except ValueError:
        speed = 100
    
    if choice == "1":
        return Car(name, speed)
    elif choice == "2":
        return Plane(name, speed)
    elif choice == "3":
        return Motorcycle(name, speed)
    else:
        return Car(name, speed)


def animal_menu(animal):
    """Interactive menu for animals."""
    while True:
        print(f"\n=== {animal.name.upper()} THE {animal.species.upper()} ===")
        print("1. Move! (Polymorphism in action)")
        print("2. Check Status")
        print("3. Rest")
        
        # Animal-specific options
        if isinstance(animal, Dog):
            print("4. Learn Trick")
        elif isinstance(animal, Fish):
            print("4. Dive Deep")
        elif isinstance(animal, Bird):
            print("4. Sing")
        
        print("5. Back to Menu")
        
        choice = input("Choose action: ").strip()
        
        if choice == "1":
            print(f"\n🎭 POLYMORPHISM: {animal.__class__.__name__}.move()")
            print(animal.move())  # Same method call, different behavior!
        
        elif choice == "2":
            print(animal.status())
        
        elif choice == "3":
            print(animal.rest())
        
        elif choice == "4":
            if isinstance(animal, Dog):
                trick = input("What trick? ").strip() or "sit"
                print(animal.learn_trick(trick))
            elif isinstance(animal, Fish):
                print(animal.dive())
            elif isinstance(animal, Bird):
                print(animal.sing())
        
        elif choice == "5":
            break
        
        else:
            print("❌ Invalid choice!")


def vehicle_menu(vehicle):
    """Interactive menu for vehicles."""
    while True:
        print(f"\n=== {vehicle.name.upper()} ===")
        print("1. Start/Stop Engine")
        print("2. Move! (Polymorphism in action)")
        print("3. Check Status")
        print("4. Refuel")
        
        # Vehicle-specific options
        if isinstance(vehicle, Car):
            print("5. Honk Horn")
        elif isinstance(vehicle, Plane):
            print("5. Land")
        elif isinstance(vehicle, Motorcycle):
            print("5. Do Wheelie")
        
        print("6. Back to Menu")
        
        choice = input("Choose action: ").strip()
        
        if choice == "1":
            if vehicle.engine_on:
                print(vehicle.stop_engine())
            else:
                print(vehicle.start_engine())
        
        elif choice == "2":
            print(f"\n🎭 POLYMORPHISM: {vehicle.__class__.__name__}.move()")
            print(vehicle.move())  # Same method call, different behavior!
        
        elif choice == "3":
            print(vehicle.status())
        
        elif choice == "4":
            print(vehicle.refuel())
        
        elif choice == "5":
            if isinstance(vehicle, Car):
                print(vehicle.honk())
            elif isinstance(vehicle, Plane):
                print(vehicle.land())
            elif isinstance(vehicle, Motorcycle):
                print(vehicle.wheelie())
        
        elif choice == "6":
            break
        
        else:
            print("❌ Invalid choice!")


def demonstrate_polymorphism(objects):
    """Interactive polymorphism demonstration."""
    if not objects:
        print("❌ No animals or vehicles created yet!")
        return
    
    print("\n🎭 === POLYMORPHISM DEMONSTRATION ===")
    print("Watch how the same move() method works differently for each object!\n")
    
    for obj in objects:
        print(f"📞 Calling {obj.name}.move():")
        print(f"📤 Result: {obj.move()}")
        print("-" * 50)
    
    input("\nPress Enter to continue...")


def main():
    """Main interactive program."""
    animals = []
    vehicles = []
    
    print("Welcome to the Interactive Polymorphism Challenge!")
    print("Create animals and vehicles, then watch polymorphism in action!")
    print("Each class implements move() differently! 🎭")
    
    while True:
        total_objects = len(animals) + len(vehicles)
        print(f"\n=== MAIN MENU === (Objects created: {total_objects})")
        print("1. Create Animal")
        print("2. Create Vehicle")
        print("3. Control Animal")
        print("4. Control Vehicle")
        print("5. Demonstrate Polymorphism")
        print("6. View All Objects")
        print("7. What is Polymorphism?")
        print("8. Exit")
        
        choice = input("\nChoose option: ").strip()
        
        if choice == "1":
            animal = create_animal()
            animals.append(animal)
            print(f"✅ {animal.name} the {animal.species} created!")
        
        elif choice == "2":
            vehicle = create_vehicle()
            vehicles.append(vehicle)
            print(f"✅ {vehicle.name} created!")
        
        elif choice == "3":
            if not animals:
                print("❌ No animals created yet!")
                continue
            
            print("\n=== YOUR ANIMALS ===")
            for i, animal in enumerate(animals, 1):
                print(f"{i}. {animal.name} the {animal.species}")
            
            try:
                selection = int(input("Select animal: ")) - 1
                if 0 <= selection < len(animals):
                    animal_menu(animals[selection])
            except (ValueError, IndexError):
                print("❌ Invalid selection!")
        
        elif choice == "4":
            if not vehicles:
                print("❌ No vehicles created yet!")
                continue
            
            print("\n=== YOUR VEHICLES ===")
            for i, vehicle in enumerate(vehicles, 1):
                print(f"{i}. {vehicle.name}")
            
            try:
                selection = int(input("Select vehicle: ")) - 1
                if 0 <= selection < len(vehicles):
                    vehicle_menu(vehicles[selection])
            except (ValueError, IndexError):
                print("❌ Invalid selection!")
        
        elif choice == "5":
            demonstrate_polymorphism(animals + vehicles)
        
        elif choice == "6":
            print(f"\n=== ALL OBJECTS ({total_objects} total) ===")
            if animals:
                print("🐾 ANIMALS:")
                for animal in animals:
                    print(f"  • {animal.status()}")
            if vehicles:
                print("🚗 VEHICLES:")
                for vehicle in vehicles:
                    print(f"  • {vehicle.status()}")
            if not animals and not vehicles:
                print("❌ No objects created yet!")
        
        elif choice == "7":
            print("\n🎓 === WHAT IS POLYMORPHISM? ===")
            print("Polymorphism means 'many forms' - the same method name can behave differently!")
            print("\n🎭 Examples from this program:")
            print("• Dog.move() → Running and wagging tail")
            print("• Fish.move() → Swimming gracefully") 
            print("• Bird.move() → Flying through clouds")
            print("• Car.move() → Driving on highway")
            print("• Plane.move() → Flying at 30,000 feet")
            print("• Motorcycle.move() → Speeding down winding road")
            print("\n✨ Same method call, completely different behaviors!")
        
        elif choice == "8":
            print(f"\n🎉 Thanks for exploring polymorphism! You created {total_objects} objects!")
            print("🎭 You've seen how the same move() method works differently for each class!")
            break
        
        else:
            print("❌ Invalid option!")


# Start the interactive program
if __name__ == "__main__":
    main()