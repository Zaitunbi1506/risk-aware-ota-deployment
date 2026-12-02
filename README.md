# Risk-aware OTA Deployment

## About the Project

This project is a simple simulation of firmware updates for 10 virtual IoT devices. It uses a pilot group of five devices to check whether an update is safe before continuing the deployment.

## Features

- Simulates 10 virtual IoT devices.
- Updates only the first five devices in the pilot group.
- Includes normal and failure test cases.
- Calculates the failure percentage.
- Stops deployment and rolls back if failures exceed 20%.
- Saves timestamped results in a CSV file.

## Requirements

Python 3. No additional libraries are required.

## How to Run

Open Terminal and enter:

```bash
cd ~/Desktop/OTA_Assessment
python3 main.py
```

Enter `normal` for a successful update test or `failure` to simulate two pilot failures.

## Expected Failure Test

Two failures out of five pilot devices result in a 40% failure rate. Since this exceeds the 20% limit, the deployment stops and all five pilot devices return to firmware version 1.0.

The remaining five devices are not updated.

## Results

The program saves the final device status and test results with timestamps in `results.csv`.

## Note

This is an academic simulation. No real firmware is flashed and no real AWS services are used.