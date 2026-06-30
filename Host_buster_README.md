# Host Buster

## Overview

Host Buster is a Python-based host discovery tool developed to understand how real network discovery works without relying on external scanning libraries. The project focuses on implementing the core networking concepts manually, including subnet calculations, IP generation, ICMP probing, TCP fallback, and UDP-based host discovery.

Instead of depending on existing frameworks such as Nmap or Scapy, this project performs the underlying calculations and network operations using Python's standard libraries (`socket` and `subprocess`) to provide a deeper understanding of how host discovery works.

---

## Features

* Manual CIDR subnet calculation
* Manual subnet mask generation using bitwise operations
* Automatic network address calculation
* Automatic host IP generation
* ICMP (Ping) host discovery
* TCP Connect fallback scanning
* UDP-based host discovery
* Object-Oriented design
* No third-party networking libraries

---

## How It Works

### 1. User Input

The user provides:

* Target IP Address
* CIDR Prefix

Example:

```text
Target : 10.64.92.99
CIDR   : 28
```

---

### 2. Subnet Calculation

The program manually generates the subnet mask using bitwise operations.

Example:

```text
CIDR: /28

Subnet Mask:
255.255.255.240
```

No built-in subnet calculation modules are used.

---

### 3. Network Address Calculation

The network address is calculated by performing a bitwise AND operation between:

```
Target IP
AND
Subnet Mask
```

Example:

```
10.64.92.99
AND
255.255.255.240
----------------
10.64.92.96
```

---

### 4. Host Generation

The tool generates every usable host address inside the subnet while excluding:

* Network Address
* Broadcast Address

Example:

```
10.64.92.97
...
10.64.92.110
```

---

### 5. ICMP Discovery

Each generated IP is tested using the system's `ping` command.

Hosts responding to ICMP Echo Requests are immediately classified as alive.

---

### 6. TCP Discovery

Hosts that fail ICMP discovery are tested using TCP Connect scans against common service ports.

Examples include:

* 22 (SSH)
* 80 (HTTP)
* 443 (HTTPS)
* 3306 (MySQL)
* 3389 (RDP)

If a TCP connection succeeds, the host is considered alive.

---

### 7. UDP Discovery

Hosts still marked as down are tested using UDP.

A UDP packet is transmitted to common UDP service ports.

Possible outcomes:

* UDP response received
* ICMP Port Unreachable received
* No response (Filtered / Unknown)

---

## Project Structure

```
Host_Buster
│
├── Input
│     ├── CIDR Processing
│     ├── Subnet Mask Generation
│     └── Network Address Calculation
│
├── IP
│     └── Converts IPv4 Address into Integer
│
├── IP_Generator
│     └── Generates every usable host
│
└── Host_Buster
      ├── ICMP Discovery
      ├── TCP Discovery
      └── UDP Discovery
```

---

## Technologies Used

* Python 3
* socket
* subprocess
* Bitwise Operations

---

## Skills Demonstrated

* Computer Networking
* IPv4 Addressing
* CIDR Subnetting
* Socket Programming
* TCP Communication
* UDP Communication
* ICMP Host Discovery
* Bit Manipulation
* Object-Oriented Programming

---

## Current Limitations

* Sequential scanning (No multithreading)
* TCP Connect Scan only
* No ARP Discovery
* No SYN Scan
* No IPv6 Support
* No Command-Line Arguments
* No Progress Indicator
* No Result Export

---

## Planned Improvements

* Multithreaded Scanning
* ARP Discovery
* SYN Scanning using Scapy
* Command-line Interface using argparse
* Banner Grabbing
* Logging
* JSON/CSV Export
* Progress Bar
* Improved UDP Classification

---

## Learning Purpose

This project was created to understand the internal working of host discovery instead of treating scanning as a black box. Every major networking concept—including subnet calculation, host generation, socket communication, and protocol fallback—is implemented manually to strengthen networking fundamentals required in penetration testing.

---

## Disclaimer

This tool is intended solely for educational purposes and should only be used on systems and networks for which you have explicit authorization.
