#!/usr/bin/env python3
"""
Steel Reinforcement Calculator
===============================
Calculates the required steel reinforcement area (As) for a beam
given a bending moment using the formula:

As = MEd / (0.9 × d × fyk)

Where:
- MEd = Design bending moment (kNm, will be converted to kNcm)
- d = Effective depth (cm)
- fyk = Characteristic yield strength of steel (kN/cm²)
- As = Required steel area (cm²)
"""

def calculate_steel_area():
    """Main function to calculate required steel reinforcement area."""

    print("=" * 50)
    print("  Steel Reinforcement Calculator")
    print("=" * 50)
    print()

    # Get input values from user
    try:
        # MEd - Bending moment in kNm
        MEd_kNm = float(input("Enter bending moment MEd (kNm): "))

        # d - Effective depth in cm
        d = float(input("Enter effective depth d (cm): "))

        # fyk - Characteristic yield strength in kN/cm²
        fyk = float(input("Enter yield strength fyk (kN/cm²): "))

        # Validate inputs (all should be positive)
        if MEd_kNm <= 0 or d <= 0 or fyk <= 0:
            print("\nError: All values must be positive numbers!")
            return

        # Convert MEd from kNm to kNcm
        MEd_kNcm = MEd_kNm * 100

        # Calculate z (lever arm)
        z = 0.9 * d

        # Calculate required steel area As
        # Formula: As = MEd / (z × fyk)
        As = MEd_kNcm / (z * fyk)

        # Display results
        print("\n" + "=" * 50)
        print("  RESULTS")
        print("=" * 50)
        print(f"\nInput values:")
        print(f"  MEd = {MEd_kNm} kNm ({MEd_kNcm} kNcm)")
        print(f"  d   = {d} cm")
        print(f"  fyk = {fyk} kN/cm²")
        print(f"  z   = 0.9 × d = {z} cm")
        print(f"\nRequired steel area:")
        print(f"  As = {As:.2f} cm²")
        print("=" * 50)

    except ValueError:
        print("\nError: Please enter valid numbers!")
    except ZeroDivisionError:
        print("\nError: Division by zero! Check your input values.")
    except Exception as e:
        print(f"\nError: {e}")


def main():
    """Main program loop."""
    while True:
        calculate_steel_area()

        # Ask if user wants to do another calculation
        print()
        again = input("Do another calculation? (y/n): ").lower().strip()

        if again != 'y' and again != 'yes':
            print("\nGoodbye!")
            break

        print("\n")


if __name__ == "__main__":
    main()
