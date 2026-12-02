
# Risk-aware OTA deployment
# Virtual IoT prototype for Activity 2

import csv
import os
from datetime import datetime

# Basic settings for our virtual IoT devices
total_devices = 10
pilot_devices = 5

old_version = "1.0"
new_version = "2.0"

failure_limit = 20


# Create the virtual IoT devices
def create_devices():
    devices = []

    for i in range(1, total_devices + 1):
        device = {
            "id": f"D{i:02}",
            "firmware": old_version,
            "health": "healthy"
        }

        devices.append(device)

    return devices


# Update the pilot devices and check their health
def update_pilot(devices, test_case):
    failed_devices = []

    # Only the first five devices are part of the pilot
    for device in devices[:pilot_devices]:
        device["firmware"] = new_version

        # Simulate two failures during the failure test
        if test_case == "failure" and device["id"] in ["D02", "D04"]:
            device["health"] = "failed"
            failed_devices.append(device["id"])
        else:
            device["health"] = "healthy"

    # Calculate the percentage of failed pilot devices
    failure_rate = (len(failed_devices) / pilot_devices) * 100

    print("\nPilot update completed.")
    print("Failed devices:", failed_devices)
    print("Failure rate:", failure_rate, "%")

    return failure_rate


# Stop the update if too many pilot devices fail
def check_deployment(devices, failure_rate):
    if failure_rate > failure_limit:
        print("\nFailure limit exceeded!")
        print("Stopping deployment and rolling back...")

        # Restore the pilot devices to the old firmware
        for device in devices[:pilot_devices]:
            device["firmware"] = old_version
            device["health"] = "rolled back"

        print("Rollback completed.")
        return "Deployment stopped"

    else:
        print("\nPilot update is successful.")
        print("The remaining devices are not updated.")

        return "Deployment can continue"


# Save the results of each test in a CSV file
def save_results(devices, test_case, failure_rate, decision):
    file_name = "results.csv"

    # Add a heading if this is the first time we save results
    file_exists = os.path.exists(file_name)

    with open(file_name, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Timestamp",
                "Test Case",
                "Device ID",
                "Firmware",
                "Health",
                "Failure Rate",
                "Decision"
            ])

        # Save the final status of every device
        for device in devices:
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                test_case,
                device["id"],
                device["firmware"],
                device["health"],
                failure_rate,
                decision
            ])

    print("\nResults saved to", file_name)


# Run the OTA deployment
def main():
    devices = create_devices()

    print("Risk-aware OTA deployment")
    print("Total devices:", total_devices)
    print("Pilot devices:", pilot_devices)

    # Choose which test to run
    test_case = input(
        "\nEnter test case (normal/failure): "
    ).strip().lower()

    if test_case not in ["normal", "failure"]:
        print("Invalid test case. Please enter normal or failure.")
        return

    # Update the pilot and check its failure rate
    failure_rate = update_pilot(devices, test_case)

    # Decide whether to continue or roll back
    decision = check_deployment(devices, failure_rate)

    # Save the final device states
    save_results(devices, test_case, failure_rate, decision)

    # Display the final status of all devices
    print("\nFinal device status:")

    for device in devices:
        print(
            device["id"],
            "| Firmware:", device["firmware"],
            "| Health:", device["health"]
        )

    print("\nFinal decision:", decision)


# Start the program
if __name__ == "__main__":
    main()
