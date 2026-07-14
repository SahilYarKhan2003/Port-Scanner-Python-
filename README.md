# Port Scanner(Python)

## Internship Details

- **Intern ID:** CITS3861
- **Full Name:** Sahil Yar Khan
- **Number of Weeks:** 6 Weeks
- **Project Name:** Port Scanner(Python)
- **Project Domain:** Cyber Security
- **Organization:** CodTech IT Solutions

## Project Scope

The scope of this task is to develop a Python-based TCP Port Scanner that scans a user-specified range of ports on an authorized target IP address or domain name.

The application identifies open TCP ports, attempts to determine the services associated with detected ports, displays the scan results, and stores the results in a text report file.

This task is intended to provide practical understanding of TCP/IP networking, socket programming, network ports, services, and basic network security concepts.

## Project Description

The Python Port Scanner is a command-line cybersecurity application developed using Python.

The application accepts an IP address or domain name and a range of port numbers from the user. It resolves the target into an IP address and attempts TCP connections to each port within the specified range.

When an open port is detected, the application displays the port number and attempts to identify the associated service. The detected open ports are also stored in `scan_report.txt` for future reference and analysis.

## Objectives

- Understand TCP/IP networking concepts.
- Learn Python socket programming.
- Scan a user-specified range of TCP ports.
- Identify open ports on an authorized target system.
- Identify common services associated with open ports.
- Generate and save port scanning results.
- Gain practical exposure to basic network security techniques.

## Features

- Accepts an IP address or domain name as input.
- Resolves domain names into IP addresses.
- Allows selection of starting and ending port numbers.
- Performs TCP connect scanning.
- Detects open TCP ports.
- Attempts to identify services associated with open ports.
- Records scan start and completion times.
- Saves detected open ports in a text report.
- Handles invalid targets and connection errors.

## Tools and Technologies Used

- Python
- Visual Studio Code
- Socket Library
- Datetime Module
- TCP/IP Networking

## Project Structure


Port Scanner (Python)/
│
├── Screenshots/
├── port_scanner.py
├── scan_report.txt
├── Task1_Port_Scanner_Documentation.pdf
├── README.md
└── requirements.txt
