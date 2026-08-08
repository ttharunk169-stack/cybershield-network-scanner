# CyberShield – Network Security Scanner

## Project Overview

CyberShield is a beginner-friendly Python-based network security scanner developed as an internship project.

The project performs basic TCP port scanning on an authorized target system and identifies whether selected network ports are open or closed.

## Objective

The main objective of this project is to understand basic network reconnaissance and identify accessible network services through TCP port scanning.

## Technologies Used

- Python 3
- Socket Programming
- TCP/IP Networking
- GitHub

## How It Works

1. The user enters an authorized target IP address.
2. The program selects commonly used TCP ports.
3. A TCP connection is attempted for each port.
4. If the connection succeeds, the port is reported
5. 5. If the connection fails, the port is reported as CLOSED.
6. The results are displayed in the terminal.

## Common Ports

| Port | Service |
|------|---------|
| 22 | SSH |
| 53 | DNS |
| 80 | HTTP |
| 443 | HTTPS |
| 8080 | HTTP Alternative |

## Example

Run the program:

```bash
python scanner.py
