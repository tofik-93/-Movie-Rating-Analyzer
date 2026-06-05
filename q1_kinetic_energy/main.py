def kinetic_energy(mass, velocity):
    """
    Calculate kinetic energy using KE = 1/2 * m * v^2
    
    Parameters:
    mass (float): object's mass in kilograms
    velocity (float): object's velocity in meters per second
    
    Returns:
    float: kinetic energy in joules
    """
    return 0.5 * mass * (velocity ** 2)

def main():
    print("Kinetic Energy Calculator")
    print("-" * 30)
    
    try:
        # Get user input
        mass = float(input("Enter object's mass in kilograms: "))
        velocity = float(input("Enter object's velocity in meters per second: "))
        
        # Validate input
        if mass < 0 or velocity < 0:
            print("Error: Mass and velocity cannot be negative.")
            return
        
        # Calculate kinetic energy
        ke = kinetic_energy(mass, velocity)
        
        # Display result
        print(f"\nKinetic Energy: {ke:.2f} joules")
        
    except ValueError:
        print("Error: Please enter valid numeric values.")

if __name__ == "__main__":
    main()