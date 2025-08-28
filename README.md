# Week 5 Python Assignment: OOP Concepts

This repository contains Python code demonstrating fundamental Object-Oriented Programming (OOP) concepts, including inheritance, encapsulation, properties, type hinting, error handling, and polymorphism.

## Files

### `class.py`

This file demonstrates inheritance and encapsulation through `Device` and `Smartphone` classes. It showcases how to build a base class and extend it with a child class, implement private attributes, and use properties for controlled access.

#### Classes:

*   **`Device`**:
    *   **Description**: Represents a generic electronic device.
    *   **Attributes**:
        *   `brand` (str): The brand of the device.
        *   `model` (str): The model of the device.
    *   **Methods**:
        *   `__init__(self, brand: str, model: str)`: Initializes a new `Device` instance.
        *   `device_info(self) -> str`: Returns a string with the device's brand and model.

*   **`Smartphone`** (inherits from `Device`):
    *   **Description**: Represents a smartphone, extending the `Device` class with specific smartphone features.
    *   **Attributes**:
        *   `brand` (str): The brand of the smartphone (inherited).
        *   `model` (str): The model of the smartphone (inherited).
        *   `storage` (str): The storage capacity (e.g., "256GB").
        *   `ram` (str): The RAM capacity (e.g., "8GB").
        *   `__battery` (int): A private attribute for the battery level (0-100).
    *   **Methods**:
        *   `__init__(self, brand: str, model: str, storage: str, ram: str, battery: int)`: Initializes a new `Smartphone` instance.
        *   `make_call(self, number: str) -> str`: Simulates making a call.
        *   `battery` (property): Allows controlled access to the `__battery` level with validation.
        *   `check_battery(self) -> str`: Returns the current battery level.
        *   `charge(self, amount: int) -> str`: Charges the battery by a given amount, with input validation.
        *   `device_info(self) -> str`: Overrides the parent method to include storage and RAM information.

#### Functionality (`class.py`):
The `class.py` file demonstrates the creation of a `Smartphone` object, displaying its information, simulating a call, checking battery level, and charging the battery. It also includes error handling for invalid charge amounts and battery level settings.

### `polymorphism.py`

This file demonstrates polymorphism through a base `Vehicle` class and several child classes (`Car`, `Plane`, `Boat`), each implementing a common `move` method in its own specific way.

#### Classes:

*   **`Vehicle`**:
    *   **Description**: A base class for all vehicles.
    *   **Methods**:
        *   `move(self)`: An abstract method that subclasses must implement to describe how the vehicle moves. Raises `NotImplementedError`.

*   **`Car`** (inherits from `Vehicle`):
    *   **Description**: Represents a car.
    *   **Methods**:
        *   `move(self) -> str`: Returns "Driving 🚗".

*   **`Plane`** (inherits from `Vehicle`):
    *   **Description**: Represents a plane.
    *   **Methods**:
        *   `move(self) -> str`: Returns "Flying ✈️".

*   **`Boat`** (inherits from `Vehicle`):
    *   **Description**: Represents a boat.
    *   **Methods**:
        *   `move(self) -> str`: Returns "Sailing ⛵".

#### Functionality (`polymorphism.py`):
The `polymorphism.py` file creates a list of different `Vehicle` types (Car, Plane, Boat) and iterates through them, calling their respective `move()` methods. This showcases how different objects can respond to the same method call in their own unique ways, a core concept of polymorphism.
