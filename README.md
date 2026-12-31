# NetPulse

**NetPulse** is a Linux network diagnostics tool designed to help users understand, monitor, and analyze the network state of a server through low-level system inspection and connectivity testing.

## Project Purpose

The goal of NetPulse is to provide visibility into the network status of a Linux server, allowing users to inspect local network sockets, evaluate port availability, and identify connectivity issues.

### Main Objectives

- **Network Analysis:** Inspect network activity and gather information about the server's network state.
- **Port Monitoring:** Identify and inspect ports currently in use or listening on the system.
- **Port Diagnostics:** Evaluate the status and accessibility of individual ports.
- **Connectivity Testing:** Determine whether a port is reachable from the probing environment.
- **Response Time Measurement:** Measure TCP connection response times to help identify potential connectivity or performance issues.
- **Loopback Detection:** Identify services bound to local loopback interfaces.

## Technologies

NetPulse is developed primarily in **Python**, using low-level system utilities and networking capabilities to collect and correlate network information.

| Technology | Purpose |
|---|---|
| Python | Core application logic and diagnostic processing. |
| Subprocess | Execute and interact with Linux system commands. |
| `ss` (iproute2) | Inspect local network sockets, listening ports, and connection states. |
| TCP Sockets | Test connectivity and measure connection response times. |

## Current Development

NetPulse is currently under development, with its initial focus on local socket inspection, TCP connectivity testing, and diagnostic state evaluation.

Future development aims to expand its monitoring and network analysis capabilities.
