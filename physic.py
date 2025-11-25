"""
Physics Calculator Module
Calculates various physics formulas: speed, distance, acceleration, force, area, energy, and power.
"""
def speed():
    """Calculate speed using formula: speed = distance / time"""
    while True:
        measure = input("Do you wanna measure in 'km/h' or 'm/s'? ").lower().strip()
        if measure not in ("m/s", "km/h", "k/h"):
            print("Invalid measurement! Please enter 'km/h' or 'm/s'.\n")
            continue

        if measure == "m/s":
            distance = get_number("Enter the distance traveled (m): ")
            time = get_number("Enter the time (s): ")


        elif measure in ("km/h", "k/h"):
            distance =  get_number("Enter the distance traveled (km): ")
            time =  get_number("Enter the time (h): ")

        
        if time == 0:
            print("Time cannot be zero! Try again. \n")
            continue
        
        result = distance / time
        if measure == "m/s":
            print(f"The speed is {result:.2f} m/s")
        elif measure in ("k/h", "km/h"):
            print(f"The speed is {result:.2f} km/h")
        
        if go_back():
            break
        print("We are continuing the calculation\n")


def distance():
    """Calculate distance using formula: distance = speed * time"""
    while True:
        measure = input("Do you wanna measure in 'km' or 'm'? ").lower().strip()
        if measure not in ("k", "km", "m"):
            print("Invalid measurement! Please enter 'km' or 'm'.\n")
            continue
        
        if measure == "m":
            speed =  get_number("Enter the speed (m/s): ")
            time =  get_number("Enter the time (s): ")

        elif measure == "km":
            speed =  get_number("Enter the speed (km/h): ")
            time =  get_number("Enter the time (h): ")

        result = speed * time
        if measure == "m":
            print(f"The distance is {result:.2f} m")
        elif measure in ("k", "km"):
            print(f"The distance is {result:.2f} km")
        
        if go_back():
            break
        print("We are continuing the calculation\n")

def acceleration():
    """Calculate acceleration using formula: acceleration = (final_velocity - initial_velocity) / time"""
    while True:
        measure = input("Do you wanna measure in 'km/h²' or 'm/s²'? ").lower().strip()
        if measure not in ("km/h2", "km/h", "m/s2", "m/s"):
            print("Invalid measurement! Please enter 'km/h²' or 'm/s²'.\n")
            continue
        if measure in ("m/s2", "m/s"):
            v_initial =  get_number("Enter the initial velocity (m/s): ")
            v_final =  get_number("Enter the final velocity (m/s): ")
            time =  get_number("Enter the time (s): ")

        elif measure in ("km/h2", "km/h"):
            v_initial =  get_number("Enter the initial velocity (km/h): ")
            v_final =  get_number("Enter the final velocity (km/h): ")
            time =  get_number("Enter the time (h): ")
        
        if time == 0:
            print("Time cannot be zero!")
            continue

        result = (v_final - v_initial) / time

        if measure in ("m/s2", "m/s"):
            print(f"The acceleration is {result:.2f} m/s²")
        elif measure in ("km/h2", "km/h"):
            print(f"The acceleration is {result:.2f} km/h²")
        
        if go_back():
            break
        print("We are continuing the calculation\n")


def force():
    """Calculate force using Newton's second law: force = mass * acceleration"""
    while True:
        mass =  get_number("Enter the mass (kg): ")
        acceleration =  get_number("Enter the acceleration (m/s²):")
        
        result = mass * acceleration
        print(f"The force is {result:.2f} N")
        
        if go_back():
            break
        print("We are continuing the calculation\n")

def area():
    """Calculate area for different shapes: rectangle, square, circle, or triangle"""
    def rectangle():
        """Calculate rectangle area: length * width"""
        while True:
            measure = input("Do you want to measure the rectangle in 'm²' or 'cm²'? ").lower().strip()
            if measure not in ("m2", "m", "cm2", "cm"):
                print("Invalid measurement! Please enter 'm²' or 'cm²'.\n")
                continue
            
            if measure in ("cm2", "cm"):
                length =  get_number("Enter the length (cm): ")
                width =  get_number("Enter the width (cm): ")

            elif measure in ("m2", "m"):
                length =  get_number("Enter the length (m): ")
                width =  get_number("Enter the width (m): ")


            result = length * width
            if measure in ("cm2", "cm"):
                print(f"The area of the rectangle is {result:.2f} cm²")
                break
            elif measure in ("m2", "m"):
                print(f"The area of the rectangle is {result:.2f} m²")
                break

    def square():
        """Calculate square area: side^2"""
        while True:
            measure = input("Do you want to measure the square in 'm²' or 'cm²'? ").lower().strip()
            if measure not in ("m2", "m", "cm2", "cm"):
                print("Invalid measurement! Please enter 'm²' or 'cm²'.\n")
                continue
            if measure in ("cm2", "cm"):
                side =  get_number("Enter the side (cm): ")
                             
            elif measure in ("m2", "m"):
                side =  get_number("Enter the side (m): ")

            result = side * side
            if measure in ("cm2", "cm"):
                print(f"The area of the square is {result:.2f} cm²")
                break
            elif measure in ("m2", "m"):
                print(f"The area of the square is {result:.2f} m²")
                break

    def circle():
        """Calculate circle area: π * radius^2"""
        PI = 3.14159
        while True:
            measure = input("Do you want to measure the circle in 'm²' or 'cm²'? ").lower().strip()
            if measure not in ("m2", "m", "cm2", "cm"):
                print("Invalid measurement! Please enter 'm²' or 'cm²'.\n")
                continue
            if measure in ("cm2", "cm"):
                radius =  get_number("Enter the radius (cm): ")

            elif measure in ("m2", "m"):
                radius =  get_number("Enter the radius (m): ")


            result = PI * (radius * radius)
            if measure in ("cm2", "cm"):
                print(f"The area of the circle is {result:.2f} cm²")
                break
            elif measure in ("m2", "m"):
                print(f"The area of the circle is {result:.2f} m²")
                break

    def triangle():
        """Calculate triangle area: (1/2) * base * height"""
        while True:
            measure = input("Do you want to measure the triangle in 'm²' or 'cm²'? ").lower().strip()
            if measure not in ("m2", "m", "cm2", "cm"):
                print("Invalid measurement! Please enter 'm²' or 'cm²'.\n")
                continue
            if measure in ("cm2", "cm"):
                base =  get_number("Enter the base (cm): ")
                height =  get_number("Enter the height (cm):")

            elif measure in ("m2", "m"):
                base =  get_number("Enter the base (m): ")
                height =  get_number("Enter the height (m):")


            result = 1/2 * (base * height)
            if measure in ("cm2", "cm"):
                print(f"The area of the triangle is {result:.2f} cm²")
                break
            elif measure in ("m2", "m"):
                print(f"The area of the triangle is {result:.2f} m²")
                break

    while True:
        shape_map = {
            "1": rectangle,
            "2": square,
            "3": circle,
            "4": triangle
            }
        choice = input("\nChoose the area you want to calculate: \n1 rectangle \n2 square \n3 circle \n4 triangle \n").strip()
        func = shape_map.get(choice)

        if func:
            func()
        else:
            print("Invalid choice! Try again.")
            continue

        if go_back():
            break
        print("We are continuing the calculation\n")


def energy():
    """Calculate energy (work) using formula: energy = force * distance"""
    while True:
        force =  get_number("Enter the force (N): ")
        distance =  get_number("Enter the distance (m): ")

        result = force * distance
        print(f"The energy is {result:.2f} J")
        
        if go_back():
            break
        print("We are continuing the calculation\n")

def power():
    """Calculate power using formula: power = (force * distance) / time"""
    while True:
        force =  get_number("Enter the force (N): ")
        distance =  get_number("Enter the distance (m): ")
        time =  get_number("Enter the time (s): ")

        result = (force * distance) / time
        print(f"The power is {result:.2f} W")
        if go_back():
            break
        print("We are continuing the calculation\n")

def get_number(prompt):
    """Ask the user for a number and validate input."""
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Invalid input! Please enter a number.")

def go_back():
    """Ask the user if they want to go back. Returns True if 'back', False otherwise."""
    back = input("=== Type 'back' to return to the main menu or press Enter to calculate again === ").lower().strip()
    if back == "back":
        print("=== Going back ===")
        return True
    return False

def main():
    """Main physics calculator menu loop."""
    while True:
        print("\n=== Welcome to the complex operations ===")
        print("=== write 'speed' to count the speed ===")
        print("=== write 'distance' to count the distance ===")
        print("=== write 'acceleration' to count the acceleration ===")
        print("=== write 'force' to count the force ===")
        print("=== write 'area' to count the area ===")
        print("=== write 'energy' to count the energy ===")
        print("=== write 'power' to count the power ===")
        print("=== If you want to go back write 'back' ===")
    
        what_to_do = input().lower().strip()
        if what_to_do == 'speed':
            speed()
        elif what_to_do == 'distance':
            distance()
        elif what_to_do == 'force':
            force()
        elif what_to_do == 'acceleration':
            acceleration()
        elif what_to_do == 'area':
            area()
        elif what_to_do == 'energy':
            energy()
        elif what_to_do == 'power':
            power()
        elif what_to_do == 'back':
            print("Thanks for using our physics calculator😊")
            break
        else:
            print("Error! Invalid input. Try again!")
            continue

if __name__ == "__main__":
    main()