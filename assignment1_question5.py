# Base class
class SmartDevice:
    def __init__(self, name):
        self.name = name

    def reset(self):
        print(f"{self.name}: Resetting generic smart device...")


# Subclass
class SmartLight(SmartDevice):
    def reset(self):
        print(f"{self.name}: Resetting smart light (turning off, clearing settings) 💡")


# Another subclass (optional, to show flexibility)
class SmartThermostat(SmartDevice):
    def reset(self):
        print(f"{self.name}: Resetting thermostat to default temperature 🌡️")


# Function demonstrating polymorphism
def reset_all_devices(devices_list):
    for device in devices_list:
        device.reset()   # Polymorphic call


# Main program
if __name__ == "__main__":
    device1 = SmartDevice("Device A")
    light1 = SmartLight("Living Room Light")
    thermostat1 = SmartThermostat("Hall Thermostat")

    devices = [device1, light1, thermostat1]

    reset_all_devices(devices)
