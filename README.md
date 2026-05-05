# Implementing HTTP Protocol via Raw Sockets

**Author:** Harshal Rohra  
**Registration Number:** RA2311029010018  
**Institution:** SRM Institute of Science and Technology  

## Overview
This project demonstrates the fundamental mechanics of the Hypertext Transfer Protocol (HTTP). By bypassing standard web libraries (like `requests` or `flask`), this project implements client-server communication from scratch using **raw TCP sockets** in Python. 

By manually constructing, sending, and parsing HTTP text strings, this project illustrates exactly how web browsers and servers communicate "under the hood" at the Application Layer (Layer 7) over a reliable TCP stream (Layer 4).

## Project Files
* `raw_server.py`: A custom Python script that opens a local TCP port (8080), listens for incoming browser connections, captures their raw HTTP GET requests, and responds with manually formatted HTTP headers and an HTML body.
* `raw_client.py`: A custom Python script that acts as a web browser. It opens a TCP connection to a target server, sends a manually typed HTTP GET request, and prints the raw response (including invisible headers and chunked encoding markers) to the terminal.

## Prerequisites
* Python 3.x installed on your system.
* A terminal/command prompt.
* A standard web browser (Chrome, Safari, Firefox).

---

## How to Run the Project

### Phase 1: Running the Local Server
1. Open a terminal instance (Tab 1) and navigate to the project directory.
2. Start the server by running:
   ```bash
   python3 raw_server.py