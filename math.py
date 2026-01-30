import math

print("Program to Calculate Sin, Cos, and Tan Using Math Module")
print("--------------------------------------------------------")

try:
    # Ask user to enter an angle in degrees
    angle_deg = float(input("Enter an angle in degrees: "))

    # Convert degrees to radians because math functions use radians
    angle_rad = math.radians(angle_deg)

    # Calculate trigonometric values
    sin_value = math.sin(angle_rad)
    cos_value = math.cos(angle_rad)

    # Handle tan safely (avoid division errors)
    if cos_value == 0:
        tan_value = "Undefined (Cosine is 0)"
    else:
        tan_value = math.tan(angle_rad)

    # Display results
    print("\nResults:")
    print("Angle in Degrees:", angle_deg)
    print("Angle in Radians:", angle_rad)
    print("Sin(", angle_deg, ") =", sin_value)
    print("Cos(", angle_deg, ") =", cos_value)
    print("Tan(", angle_deg, ") =", tan_value)

except ValueError:
    print("Error: Please enter a valid numeric value.")
