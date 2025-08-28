# Base class
class Device:
    def __init__(self, brand, model):
        """
        Initializes a Device object with a brand and model.        
        Args:
            brand (str): The brand of the device.
            model (str): The model of the device.
        """
        self.brand = brand
        self.model = model
    
    def device_info(self):
        """
        Returns a string with the brand and model of the device.        
        Returns:
            str: The device info string.
        """
        return f"{self.brand} {self.model}"

# Child class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, ram, battery):
        # Call parent class constructor
        """
        Initializes a Smartphone object with a brand, model, storage, RAM, and battery capacity.        
        Args:
            brand (str): The brand of the smartphone.
            model (str): The model of the smartphone.
            storage (str): The storage capacity of the smartphone.
            ram (str): The RAM capacity of the smartphone.
            battery (int): The battery capacity in percentage (0-100).
        """
        super().__init__(brand, model)
        self.storage = storage
        self.ram = ram
        self.__battery = battery  # Encapsulation (private attribute)

    def make_call(self, number):
        """
        Makes a call to the specified number from the smartphone.
        Args:
            number (str): The phone number to call.
        Returns:
            str: A string with the phone call information.
        """
        return f"Calling {number} from {self.device_info()}..."

    def check_battery(self):
        """
        Returns the current battery level of the smartphone as a percentage.        
        Returns:
            str: A string with the battery level information.
        """
        return f"Battery level: {self.__battery}%"

    def charge(self, amount):
        """
        Charges the smartphone's battery by the specified amount and returns the new battery level as a percentage.        
        Args:
            amount (int): The amount to charge the battery by.        
        Returns:
            str: A string with the new battery level information.
        """
        self.__battery = min(100, self.__battery + amount)
        return f"Battery charged to {self.__battery}%"

    def device_info(self):
        """
        Returns a string with the device information including brand, model, storage, and RAM.        
        Returns:
            str: A string with the device information.
        """
        base_info = super().device_info()
        return f"{base_info}, Storage: {self.storage}, RAM: {self.ram}"

# usage
if __name__ == "__main__":
    phone1 = Smartphone("Apple", "iPhone 15", "256GB", "8GB", 80)
    print(phone1.device_info())
    print(phone1.make_call("+123456789"))
    print(phone1.check_battery())
    print(phone1.charge(15))
