## TCP Chat Application – System Architecture

## Overview

This document explains the architecture and communication flow of the Python TCP Chat Application.
The application follows a client-server architecture, where multiple clients connect to a central TCP server to exchange messages.
The server manages client connections and distributes messages to other connected users.

## System Architecture Diagram

                  TCP CHAT APPLICATION
                  ====================

                  +------------------+
                  |                  |
                  |    TCP SERVER    |
                  |                  |
                  |  IP: 0.0.0.0     |
                  |  PORT: 5555      |
                  |                  |
                  +--------+---------+
                           |
                    TCP CONNECTIONS
                           |
          +----------------+----------------+
          |                |                |
          |                |                |
    +-----+------+  +------+-----+  +-------+-----+
    |            |  |            |  |             |
    |  CLIENT 1  |  |  CLIENT 2  |  |  CLIENT 3   |
    |            |  |            |  |             |
    |   Alice    |  |    Bob     |  |   Charlie   |
    |            |  |            |  |             |
    +------------+  +------------+  +-------------+

## Main Components

# TCP Server

The server is the central communication point.
Responsibilities:
- Create a TCP socket.
- Bind to an IP address and port.
- Listen for incoming connections.
- Accept client connections.
- Maintain a collection of connected clients.
- Receive messages from clients.
- Broadcast messages to other connected clients.
- Detect and handle disconnections.

# Python modules:

python
import socket
import threading

# TCP Client

The client is the application used by individual chat participants.
Responsibilities:
- Create a TCP socket.
- Connect to the server.
- Submit a username.
- Send chat messages.
- Receive messages from the server.
- Disconnect when finished.

# Python modules:

python
import socket
import threading

# Threading

Threading allows the server to handle multiple connected clients concurrently.
Each accepted client connection is assigned a separate thread.
This prevents one connected client from blocking the server's handling of other clients while waiting for incoming messages.

## Communication Flow

The application follows these steps:

Step 1: Server Initialization
The server creates a TCP socket and binds it to port 5555.

Step 2: Server Listening
The server enters listening mode and waits for client connections.

Step 3: Client Connection
A client creates a socket and connects to the server using its IP address and port number.

Step 4: Client Identification
The server requests a username from the client.

Step 5: Message Transmission
The client sends a message through its established TCP connection.

Step 6: Message Reception
The server receives the transmitted data.

Step 7: Message Broadcasting
The server distributes the message to other connected clients.

Step 8: Client Disconnection
When a client exits, the server removes its connection from the active client collection.

## Message Flow Diagram

       ALICE                    SERVER                    BOB
         |                         |                        |
         |------ Connect ---------->|                        |
         |                         |<------ Connect --------|
         |                         |                        |
         |------ Username -------->|                        |
         |                         |<------ Username -------|
         |                         |                        |
         |------ Message --------->|                        |
         |                         |                        |
         |                         |------ Broadcast ------>|
         |                         |                        |
         |<----- Response ---------|<------ Message --------|
         |                         |                        |

## Network Configuration

Parameter	    Value
Protocol	    TCP
Address family	IPv4
Socket type	    SOCK_STREAM
Server IP	    0.0.0.0
Server port	    5555
Transport layer	TCP
App language	Python

Note: 0.0.0.0 means the server listens on all available IPv4 network interfaces. Clients should connect using the server's actual reachable IP address, not 0.0.0.0.

## Important TCP Socket Methods

Method	    Description
socket()	Creates a network socket.
bind()	    Assigns an IP address and port.
listen()	Makes the server ready for incoming connections.
accept()	Accepts a client connection.
connect()	Establishes a client connection.
sendall()	Sends data over the connection.
recv()	    Receives incoming data.
close()	    Closes the socket connection.

## Design Considerations

- Reliability
TCP provides reliable and ordered byte-stream delivery.

- Concurrency
Threading allows the application to handle multiple clients.

- Scalability
The application is suitable for demonstrating a small multi-client system. A production system would require more advanced concurrency and resource management.

- Security
The educational implementation does not encrypt messages or authenticate users.
For production use, implement TLS, authentication, input validation, and appropriate resource limits.

- Message Framing
TCP transmits a continuous stream of bytes rather than individual messages.
This project uses newline delimiters to separate chat messages. A more robust implementation should also handle partial messages, message size limits, and connection failures.

## Summary

The architecture demonstrates how multiple network clients communicate through a central TCP server.
Students should understand the relationship between:

- Clients and servers.
- IP addresses and port numbers.
- TCP connections.
- Socket programming.
- Message transmission.
- Multithreading.

This architecture forms the foundation for understanding real-world network applications.