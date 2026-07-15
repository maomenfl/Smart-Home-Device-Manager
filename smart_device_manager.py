# Smart Home Device Manager
# A console prototype for Bright Minds Academy.
# Device records are stored in memory only, so they are lost
# when the program closes. This is an acknowledged limitation.


def display_menu():
    # Show the five main options.
    print()
    print("Smart Home Device Manager")
    print("1. Add New Device")
    print("2. Update Device Status")
    print("3. View All Devices")
    print("4. Search for a Device")
    print("5. Exit")


def find_device(devices, device_name):
    # Return the stored key that matches the entered name, ignoring
    # capitalisation and surrounding spaces. Return "" if no match.
    normalised_name = device_name.strip().lower()
    for existing_name in devices:
        if existing_name.strip().lower() == normalised_name:
            return existing_name
    return ""


def add_device(devices):
    # Add a new device after checking the name and location.
    device_name = input("Enter the device name: ").strip()
    if device_name == "":
        print("The device name cannot be blank. Please enter a name such as Smart Light A1.")
        return

    matched_device = find_device(devices, device_name)
    if matched_device != "":
        print("A device with this name already exists, so it was not added again.")
        return

    location = input("Enter the room or location: ").strip()
    if location == "":
        print("The location cannot be blank. Please enter a room such as Room 1.")
        return

    # A new device always starts with the status Offline.
    devices[device_name] = [location, "Offline"]
    print("The device was added successfully with the status Offline.")


def update_device_status(devices):
    # Change the status of an existing device using a numbered menu.
    device_name = input("Enter the name of the device to update: ").strip()
    matched_device = find_device(devices, device_name)
    if matched_device == "":
        print("Sorry, no device matching that name was found. Please check the spelling or view all devices first.")
        return

    print("Choose the new status:")
    print("1. Online")
    print("2. Offline")
    print("3. Under Maintenance")
    status_choice = input("Enter your choice (1-3): ").strip()

    if status_choice == "1":
        new_status = "Online"
    elif status_choice == "2":
        new_status = "Offline"
    elif status_choice == "3":
        new_status = "Under Maintenance"
    else:
        print("That was not a valid status choice. Please choose 1, 2 or 3. The status was not changed.")
        return

    # Index 1 of the list holds the status.
    devices[matched_device][1] = new_status
    print("The status of " + matched_device + " was updated to " + new_status + ".")


def view_all_devices(devices):
    # Display every stored device, or a helpful message if none exist.
    if len(devices) == 0:
        print("No device records are available yet. Please add a device using option 1.")
        return

    print("Current device records:")
    for device_name in devices:
        device_details = devices[device_name]
        print("Name: " + device_name + " | Location: " + device_details[0] + " | Status: " + device_details[1])


def search_device(devices):
    # Find one device by name, ignoring capitalisation.
    device_name = input("Enter the device name to search for: ").strip()
    matched_device = find_device(devices, device_name)
    if matched_device == "":
        print("Sorry, no device matching that name was found. Please check the spelling or view all devices first.")
    else:
        device_details = devices[matched_device]
        print("Name: " + matched_device + " | Location: " + device_details[0] + " | Status: " + device_details[1])


def main():
    # Create the empty dictionary and repeat the menu until Exit.
    devices = {}
    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_device(devices)
        elif choice == "2":
            update_device_status(devices)
        elif choice == "3":
            view_all_devices(devices)
        elif choice == "4":
            search_device(devices)
        elif choice == "5":
            print("Thank you for using the Smart Home Device Manager. Goodbye.")
            break
        else:
            print("That choice was not recognised. Please enter a number from 1 to 5.")


# Run main() only when this file is executed directly.
if __name__ == "__main__":
    main()