# HTTP Enumerator

## Overview

HTTP Enumerator is a lightweight Python tool developed to understand how HTTP communication works by directly interacting with web servers and inspecting their responses.

The project sends an HTTP GET request to a target URL and extracts important information from the server's response, including the HTTP status code and response headers.

The primary goal of this project is educational—to build a deeper understanding of HTTP requests, HTTP responses, and how web servers communicate with clients before moving on to more advanced web enumeration and penetration testing techniques.

---

## Features

* Sends HTTP GET requests
* Retrieves HTTP status codes
* Retrieves HTTP response headers
* Simple Object-Oriented implementation
* Uses Python Requests library

---

## How It Works

### 1. User Input

The user enters the target URL.

Example:

```text
https://example.com
```

---

### 2. HTTP Request

The tool sends an HTTP GET request using the Requests library.

```python
requests.get(url)
```

---

### 3. Server Response

The server returns an HTTP response containing:

* Status Code
* Response Headers
* Response Body

This project currently extracts:

* HTTP Status Code
* HTTP Headers

---

### 4. Output

Example:

```text
Status Code:
200

Headers:
Server: nginx
Content-Type: text/html
Content-Length: 648
Connection: keep-alive
...
```

---

## Project Structure

```
HTTP_Enumerator
│
└── HTTP_Enumerator
      ├── Send HTTP GET Request
      ├── Receive Response
      ├── Extract Status Code
      └── Extract Headers
```

---

## Technologies Used

* Python 3
* Requests Library

---

## Skills Demonstrated

* HTTP Protocol Fundamentals
* Client-Server Communication
* HTTP Request/Response Handling
* Response Header Analysis
* Object-Oriented Programming
* Python Requests Library

---

## Example Usage

```
$ python3 http_enumerator.py

Enter the target URL:
https://example.com
```

Output:

```
Status Code : 200

Headers :

Server : nginx
Content-Type : text/html
Content-Length : 648
...
```

---

## Current Limitations

This project currently supports:

* HTTP GET requests only
* Status Code extraction
* Header extraction

It does not currently perform:

* Banner Grabbing
* Technology Fingerprinting
* Directory Enumeration
* Subdomain Enumeration
* Cookie Analysis
* Redirect Analysis
* TLS Certificate Inspection
* HTTP Method Discovery
* Security Header Analysis

---

## Planned Improvements

Future versions may include:

* HTTP Method Enumeration
* Redirect Detection
* Cookie Inspection
* Security Header Analysis
* Technology Fingerprinting
* Server Banner Detection
* Response Time Measurement
* CLI Arguments using argparse
* JSON Export
* Multi-threaded URL Enumeration

---

## Learning Purpose

This project was built to understand how HTTP communication works at a practical level. Rather than relying on automated web reconnaissance frameworks, the objective is to manually explore how web servers respond to client requests and gradually build more advanced web enumeration tools from these fundamentals.

---

## Disclaimer

This project is intended for educational purposes only. Use it only on systems and web applications for which you have explicit authorization.
