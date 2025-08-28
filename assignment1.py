# 🏗️ Assignment 1: Design Your Own Class! (Interactive Version)

print("🏗️ === ASSIGNMENT 1: INTERACTIVE SMARTPHONE MANAGER === 🏗️\n")

# ============= SMARTPHONE CLASS SYSTEM =============

class Smartphone:
    """Base Smartphone class with common attributes and methods."""
    
    total_smartphones = 0
    
    def __init__(self, brand, model, storage, price, color):
        """Constructor to initialize each smartphone with unique values."""
        self.brand = brand
        self.model = model
        self.storage = storage
        self.price = price
        self.color = color
        
        # Private/Protected attributes (encapsulation)
        self._battery_level = 100
        self.__serial_number = f"{brand[:2].upper()}{Smartphone.total_smartphones + 1:04d}"
        
        self.apps_installed = []
        self.is_on = False
        
        Smartphone.total_smartphones += 1
        print(f"📱 Created: {self.brand} {self.model} (Serial: {self.__serial_number})")
    
    def power_on(self):
        if not self.is_on:
            self.is_on = True
            return f"🔋 {self.brand} {self.model} powered ON!"
        return f"📱 {self.brand} {self.model} is already on."
    
    def power_off(self):
        if self.is_on:
            self.is_on = False
            return f"😴 {self.brand} {self.model} powered OFF."
        return f"📱 {self.brand} {self.model} is already off."
    
    def install_app(self, app_name):
        if self.is_on:
            if app_name not in self.apps_installed:
                self.apps_installed.append(app_name)
                return f"📲 Installed '{app_name}'"
            return f"⚠️ '{app_name}' already installed!"
        return "❌ Phone must be ON!"
    
    def make_call(self, number):
        if self.is_on and self._battery_level > 5:
            self._battery_level -= 5
            return f"📞 Calling {number}... Battery: {self._battery_level}%"
        elif not self.is_on:
            return "❌ Phone must be ON!"
        else:
            return "🔋 Battery too low!"
    
    def charge_battery(self):
        self._battery_level = 100
        return f"🔌 {self.brand} {self.model} fully charged!"
    
    def get_status(self):
        status = "ON" if self.is_on else "OFF"
        return f"""
📱 {self.brand} {self.model} ({self.color})
Status: {status} | Battery: {self._battery_level}% | Apps: {len(self.apps_installed)}
Storage: {self.storage}GB | Price: ${self.price}
Serial: {self.__serial_number}"""
    
    def get_battery_level(self):
        return self._battery_level


class GamingPhone(Smartphone):
    """Gaming-focused smartphone - INHERITANCE from Smartphone."""
    
    def __init__(self, brand, model, storage, price, color, gpu_type):
        super().__init__(brand, model, storage, price, color)  # Inherit parent constructor
        self.gpu_type = gpu_type
        self.gaming_mode = False
    
    def enable_gaming_mode(self):
        if self.is_on:
            self.gaming_mode = True
            return f"🎮 Gaming mode ENABLED! GPU: {self.gpu_type}"
        return "❌ Phone must be ON!"
    
    def disable_gaming_mode(self):
        self.gaming_mode = False
        return f"🎮 Gaming mode DISABLED"
    
    def play_game(self, game_name):
        if self.is_on and self._battery_level > 10:
            battery_drain = 10 if self.gaming_mode else 15
            self._battery_level -= battery_drain
            mode = "Gaming Mode" if self.gaming_mode else "Normal Mode"
            return f"🎮 Playing '{game_name}' ({mode}) - Battery: {self._battery_level}%"
        elif not self.is_on:
            return "❌ Phone must be ON!"
        else:
            return "🔋 Battery too low!"
    
    # POLYMORPHISM - Override parent method
    def get_status(self):
        base_status = super().get_status()
        gaming_status = "ON" if self.gaming_mode else "OFF"
        return base_status + f"\n🎮 Gaming Mode: {gaming_status} | GPU: {self.gpu_type}"


class CameraPhone(Smartphone):
    """Camera-focused smartphone - INHERITANCE from Smartphone."""
    
    def __init__(self, brand, model, storage, price, color, megapixels):
        super().__init__(brand, model, storage, price, color)  # Inherit parent constructor
        self.megapixels = megapixels
        self.photos_taken = 0
        self.camera_mode = "Auto"
    
    def take_photo(self, subject="Photo"):
        if self.is_on and self._battery_level > 3:
            self._battery_level -= 3
            self.photos_taken += 1
            return f"📸 Photo #{self.photos_taken}: '{subject}' ({self.camera_mode} mode) - Battery: {self._battery_level}%"
        elif not self.is_on:
            return "❌ Phone must be ON!"
        else:
            return "🔋 Battery too low!"
    
    def change_camera_mode(self, mode):
        modes = ["Auto", "Portrait", "Night", "Pro"]
        if mode in modes:
            self.camera_mode = mode
            return f"📷 Camera mode: {mode}"
        return f"❌ Invalid mode! Options: {', '.join(modes)}"
    
    # POLYMORPHISM - Override parent method
    def get_status(self):
        base_status = super().get_status()
        return base_status + f"\n📷 Camera: {self.megapixels}MP | Mode: {self.camera_mode} | Photos: {self.photos_taken}"


# ============= INTERACTIVE PROGRAM =============

def create_smartphone():
    """Interactive smartphone creation."""
    print("\n=== CREATE YOUR SMARTPHONE ===")
    print("1. Basic Smartphone")
    print("2. Gaming Phone") 
    print("3. Camera Phone")
    
    choice = input("Choose phone type (1-3): ").strip()
    
    print("\nEnter phone details:")
    brand = input("Brand: ").strip() or "Generic"
    model = input("Model: ").strip() or "Phone"
    
    try:
        storage = int(input("Storage (GB): ") or "128")
        price = float(input("Price ($): ") or "500")
    except ValueError:
        storage, price = 128, 500
        print("Using default storage (128GB) and price ($500)")
    
    color = input("Color: ").strip() or "Black"
    
    if choice == "1":
        return Smartphone(brand, model, storage, price, color)
    elif choice == "2":
        gpu = input("GPU type: ").strip() or "Standard GPU"
        return GamingPhone(brand, model, storage, price, color, gpu)
    elif choice == "3":
        try:
            mp = int(input("Camera megapixels: ") or "12")
        except ValueError:
            mp = 12
        return CameraPhone(brand, model, storage, price, color, mp)
    else:
        return Smartphone(brand, model, storage, price, color)


def phone_menu(phone):
    """Interactive menu for smartphone operations."""
    while True:
        print(f"\n=== {phone.brand} {phone.model} MENU ===")
        print("1. Power On/Off")
        print("2. Check Status")
        print("3. Install App")
        print("4. Make Call")
        print("5. Charge Battery")
        
        # Phone-specific options
        if isinstance(phone, GamingPhone):
            print("6. Gaming Mode On/Off")
            print("7. Play Game")
        elif isinstance(phone, CameraPhone):
            print("6. Take Photo")
            print("7. Change Camera Mode")
        
        print("8. Back to Main Menu")
        
        choice = input("\nChoose option: ").strip()
        
        if choice == "1":
            if phone.is_on:
                print(phone.power_off())
            else:
                print(phone.power_on())
        
        elif choice == "2":
            print(phone.get_status())
        
        elif choice == "3":
            app = input("App name to install: ").strip()
            if app:
                print(phone.install_app(app))
        
        elif choice == "4":
            number = input("Phone number to call: ").strip()
            if number:
                print(phone.make_call(number))
        
        elif choice == "5":
            print(phone.charge_battery())
        
        elif choice == "6":
            if isinstance(phone, GamingPhone):
                if phone.gaming_mode:
                    print(phone.disable_gaming_mode())
                else:
                    print(phone.enable_gaming_mode())
            elif isinstance(phone, CameraPhone):
                subject = input("Photo subject: ").strip() or "Unknown"
                print(phone.take_photo(subject))
        
        elif choice == "7":
            if isinstance(phone, GamingPhone):
                game = input("Game name: ").strip() or "Mobile Game"
                print(phone.play_game(game))
            elif isinstance(phone, CameraPhone):
                mode = input("Camera mode (Auto/Portrait/Night/Pro): ").strip()
                print(phone.change_camera_mode(mode))
        
        elif choice == "8":
            break
        
        else:
            print("❌ Invalid option!")


def main():
    """Main interactive program."""
    phones = []
    
    print("Welcome to the Interactive Smartphone Manager!")
    print("This demonstrates OOP concepts: Classes, Inheritance, Encapsulation, Polymorphism")
    
    while True:
        print(f"\n=== MAIN MENU === (Total phones: {len(phones)})")
        print("1. Create New Smartphone")
        print("2. Select Existing Phone")
        print("3. View All Phones")
        print("4. Show OOP Concepts")
        print("5. Exit")
        
        choice = input("\nChoose option: ").strip()
        
        if choice == "1":
            phone = create_smartphone()
            phones.append(phone)
            print(f"\n✅ Phone created! Total phones: {len(phones)}")
        
        elif choice == "2":
            if not phones:
                print("❌ No phones created yet!")
                continue
            
            print("\n=== YOUR PHONES ===")
            for i, phone in enumerate(phones, 1):
                print(f"{i}. {phone.brand} {phone.model}")
            
            try:
                selection = int(input("Select phone number: ")) - 1
                if 0 <= selection < len(phones):
                    phone_menu(phones[selection])
                else:
                    print("❌ Invalid phone number!")
            except ValueError:
                print("❌ Enter a valid number!")
        
        elif choice == "3":
            if not phones:
                print("❌ No phones created yet!")
            else:
                print("\n=== ALL PHONES ===")
                for i, phone in enumerate(phones, 1):
                    print(f"\n{i}. {phone.get_status()}")
        
        elif choice == "4":
            print("\n🎓 === OOP CONCEPTS DEMONSTRATED ===")
            print("✅ CLASSES: Smartphone, GamingPhone, CameraPhone")
            print("✅ OBJECTS: Each phone you create is an object")
            print("✅ CONSTRUCTORS: __init__() creates phones with unique values")
            print("✅ INHERITANCE: GamingPhone & CameraPhone inherit from Smartphone")
            print("✅ ENCAPSULATION: _battery_level (protected), __serial_number (private)")
            print("✅ POLYMORPHISM: get_status() works differently for each phone type")
            print("✅ METHOD OVERRIDING: Child classes customize parent methods")
        
        elif choice == "5":
            print(f"\n🎉 Thank you! You created {len(phones)} phones demonstrating OOP!")
            break
        
        else:
            print("❌ Invalid option!")


# Start the interactive program
if __name__ == "__main__":
    main()