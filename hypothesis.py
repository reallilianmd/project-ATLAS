
import time
import random
import os
import platform
import json

filename = "config.json"


def load_config(filename):
    # Default configuration used when the file is missing or invalid.
    default_data = {"owner_name": ""}

    # Attempt to load the existing configuration.
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

    # Create a default configuration if the file does not exist.
    except FileNotFoundError:
        data = default_data.copy()

    # Recover from corrupted JSON.
    except json.JSONDecodeError:
        print("ATLAS: Configuration file is corrupted.")
        data = default_data.copy()

    # Make sure the loaded JSON is a dictionary.
    if not isinstance(data, dict):
        print("ATLAS: Invalid configuration structure.")
        data = default_data.copy()

    # Retrieve the owner's name safely.
    owner = data.get("owner_name", "")

    # Make sure the owner's name is a string.
    if not isinstance(owner, str):
        owner = ""

    # Ask for a name if none is configured.
    if not owner.strip():
        while True:
            try:
                owner = input("What is your name? ").strip()

                if not owner:
                    raise ValueError("Name cannot be empty.")

                data["owner_name"] = owner
                break

            except ValueError as e:
                print(f"Error: {e}")

    # Save the configuration to the JSON file.
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    # Return the completed configuration.
    return data


# Load configuration and retrieve the owner's name.
data = load_config(filename)
owner = data["owner_name"]

status_on = True

print(f"Welcome back {owner}, how may I be of assistance today?")


def scan_():
    # Clear the terminal.
    print("\033[H\033[J", end="")

    n = "##"
    count = 0

    # Display a scanning animation from 0% to 100%.
    while count <= 10:
        print(f"Scanning: {count * 10}%")
        print(n)

        n += "##"
        count += 1

        time.sleep(0.5)

        # Move the cursor up and clear the previous lines.
        print("\033[1A\x1b[2K" * 2, end="")


def system_status():
    scan_()
    print("System Status: On")

    time.sleep(1)
    input("Press any key to continue...")

    print("\033[H\033[J", end="")
    return


def integrity_status():
    scan_()
    time.sleep(1)

    print("Integrity Status: On")

    input("Press any key to continue...")
    print("\033[H\033[J", end="")
    return


def hardware_usage():
    scan_()

    # These are simulated values, not actual hardware measurements.
    print(f"CPU: {random.randint(1, 100)}%")
    print(f"GPU: {random.randint(1, 100)}%")
    print(f"RAM: {random.randint(1, 100)}%")

    time.sleep(1)
    input("Press any key to continue...")

    print("\033[H\033[J", end="")
    return


def system_info():
    scan_()

    # Display information about the current environment.
    print(f"Current Python Version: {platform.python_version()}")
    print("Server OS:", platform.platform())
    print("Container Hostname:", platform.node())
    print("Current Working Directory:", os.getcwd())
    print("Environment Variables:", len(os.environ))

    time.sleep(1)
    input("Press any key to continue...")

    print("\033[H\033[J", end="")
    return


# Main ATLAS command loop.
while status_on:
    print("1: System Status")
    print("2: Integrity Status")
    print("3: Hardware Usage")
    print("4: System Information")
    print("0: Exit")

    # Convert the user's input into an integer.
    try:
        cmd = int(input("Enter a command: "))

    except ValueError:
        print("That is not a valid number.")
        time.sleep(1)
        continue

    # Execute the selected command.
    match cmd:
        case 1:
            system_status()

        case 2:
            integrity_status()

        case 3:
            hardware_usage()

        case 4:
            system_info()

        case 0:
            status_on = False

        case _:
            print("Select a valid command.")
            time.sleep(1)
