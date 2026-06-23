# Network Enumerator

A Python-based network reconnaissance tool that performs TCP port scanning and service detection on a target host.

## Features

* Scan a target using either a URL or IP address
* Automatic DNS resolution for domain names
* Custom port range selection
* TCP port scanning using Python sockets
* Service identification for discovered open ports
* Object-Oriented Programming (OOP) based design
* Displays open ports and associated services

## Technologies Used

* Python 3
* Socket Library
* Networking Fundamentals
* Object-Oriented Programming (OOP)

## Usage

Run the tool:

```bash
python3 networkenumerator.py
```

Select the target type:

```text
1: URL
2: IP Address
```

Provide a port range:

```text
Start Port: 1
End Port: 1000
```

Example Output:

```text
Target: 104.20.42.205

Open Ports: [80, 443]

Total Open Ports: 2

Services:
80 -> http
443 -> https
```

## Project Structure

```text
Inputs
 ├── Handles target input
 └── Resolves URLs to IP addresses

PortInput
 └── Handles custom port ranges

Socket_connection
 ├── Performs TCP port scanning
 ├── Detects open ports
 └── Identifies services
```

## Future Improvements

* Multi-threaded scanning
* Banner grabbing
* Result export to files
* Better exception handling
* Logging support
* Service version detection

## Learning Objectives

This project was built to strengthen:

* Python programming
* Socket programming
* Networking concepts
* Object-Oriented Programming
* Cybersecurity tool development

## Disclaimer

This tool is intended for educational purposes and authorized security testing only.
