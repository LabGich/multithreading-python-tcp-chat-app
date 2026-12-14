## TCP Chat Application Using Python Sockets

# !Python !Networking !Project !License

## Introduction

Welcome to the TCP Chat Application practical lesson!
In this project, we will develop a simple client-server chat application using Python socket programming.
The application allows multiple users to connect to a central server and exchange messages in real time over a TCP network connection.
This project introduces students to fundamental computer networking concepts and demonstrates how network applications communicate using sockets.
By the end of this lesson, students should understand how a basic messaging application works behind the scenes.

## Learning Objectives

At the end of this practical lesson, students should be able to:
- Explain the concept of socket programming.
- Differentiate between TCP and UDP protocols.
- Understand the client-server communication model.
- Create a TCP server using Python.
- Develop a TCP client application.
- Establish connections between clients and a server.
- Send and receive messages over a network.
- Use Python threading to handle multiple clients.
- Understand how a server broadcasts messages to connected clients.
- Test and troubleshoot basic network applications.

## Prerequisites

Students should have basic knowledge of:
- Python programming.
- Variables and functions.
- Conditional statements and loops.
- Basic networking concepts.
- Command-line or terminal operations.
- Required Software
- Python 3.2 or later
- Visual Studio Code or another Python editor.
- Windows, Linux, or macOS.
- Git (recommended).

No external Python libraries are required.

## Understanding the Concepts

# What is Socket Programming?

Socket programming is a technique used to enable communication between two or more computers over a network.
A socket is an endpoint through which applications send and receive data.
In this project, we use Python's built-in socket module.

python
import socket

# What is TCP?

TCP stands for Transmission Control Protocol.
It is a connection-oriented transport-layer protocol that provides:
- Reliable data delivery.
- Ordered data transmission.
- Error detection and retransmission.
- Flow control.
- Connection management.
TCP is commonly used by applications such as web browsing, email, and file transfers.

# What is a Client-Server Architecture?

Client-server architecture is a communication model in which:
- The server waits for incoming connections.
- Clients initiate connections to the server.
- The server receives and processes client requests.
- The server can send information back to clients.

# How Our Chat Application Works

The application follows this communication structure:

                 TCP CHAT SERVER
                 IP: 127.0.0.1
                 PORT: 5555
                       |
          +------------+------------+
          |            |            |
       CLIENT 1     CLIENT 2     CLIENT 3
        Alice         Bob         Charlie


When a client sends a message:
- The client connects to the server.
- The server accepts the connection.
- The client provides a username.
- The client sends a message.
- The server receives the message.
- The server broadcasts it to other connected clients.

## Project Structure

Create a project folder named tcp-chat.
The folder should contain the following files:

tcp-chat/
│
├── server.py
├── client.py
├── README.md
│
└── LICENSE

# File Descriptions

File        Description
server.py	Handles incoming client connections and broadcasts messages.
client.py	Connects to the server and allows users to exchange messages.
README.md	Contains project documentation and learning instructions.
LICENSE	 Defines the permitted use of the project.

## Setting Up the Project

Step 1: Install Python
Download Python from:
https://www.python.org/downloads/
Verify the installation:
- bash
- python --version

Depending on your operating system, you may need:
- bash
- python3 --version

Step 2: Clone the GitHub Repository
Open your terminal and execute:
- bash
- git clone https://github.com/YOUR-USERNAME/tcp-chat.git

Navigate into the project directory:
- bash
- cd tcp-chat

Alternatively, download the repository as a ZIP file and extract it.

Step 3: Open the Project
Open the project folder in Visual Studio Code or your preferred Python editor.


## Environment Configuration

This project uses environment variables to configure
the TCP server and client.

We use `python-dotenv` to load configuration from
a `.env` file.

### Setup

Install the dependencies:

```bash
pip install -r requirements.txt
```

Create your environment configuration:

```bash
cp .env.example .env
```

On Windows Command Prompt:

```cmd
copy .env.example .env
```

### Configuration Variables

| Variable | Default | Description |
|---|---|---|
| HOST | 0.0.0.0 | Server listening interface |
| SERVER_HOST | 127.0.0.1 | Server address used by clients |
| PORT | 5555 | TCP communication port |

### Example .env

```dotenv
HOST=0.0.0.0
SERVER_HOST=127.0.0.1
PORT=5555
```

### Important

- Never commit your `.env` file to GitHub.
- Commit `.env.example` so other developers can
  configure their own environments.
- Use `127.0.0.1` for clients running on the same
  computer as the server.
- Use the server computer's LAN IP address for
  clients connecting over a local network.


## Practical Implementation

We will develop the application in two parts.

Part A: Developing the TCP Server
The server is responsible for:
- Listening for incoming connections.
- Accepting multiple clients.
- Receiving messages.
- Broadcasting messages.
- Managing client disconnections.

The server uses Python's socket and threading modules.
Important socket methods:
Method	    Purpose
socket()	Creates a socket.
bind()	    Associates a socket with an IP address and port.
listen()	Enables the server to accept connections.
accept()	Accepts an incoming connection.
recv()	    Receives data.
sendall()	Sends all supplied data.
close()	    Closes a socket.
Open server.py and implement the server code provided in this repository.

Part B: Developing the TCP Client
The client is responsible for:
- Establishing a connection with the server.
- Providing a username.
- Sending chat messages.
- Receiving messages from other users.
- Disconnecting from the server.

The client uses:
python
import socket
import threading

Important socket methods:
Method	    Purpose
connect()	Connects to a remote server.
sendall()	Sends data to the server.
recv()	    Receives data from the server.
close()	    Closes the connection.

Open client.py and implement the client code provided in this repository.

## Running the Application

We will use three terminal windows to simulate multiple users.

Terminal 1: Start the Server
bash
python server.py

Expected output:
TCP Chat Server running on 0.0.0.0:5555

Terminal 2: Connect the First Client
bash
python client.py

Enter a username:
Enter your username: Alice

Terminal 3: Connect the Second Client
bash
python client.py

Enter another username:
Enter your username: Bob

You can open additional terminals to connect more users.

Expected Communication

Alice sends:
Hello everyone!

Bob receives:
Alice: Hello everyone!

Bob responds:
Hello Alice!


Alice receives:
Bob: Hello Alice!

To leave the chat, type:
/quit

## Practical Exercises

Students should complete the following activities.

Exercise 1: Understanding Socket Programming

Import the Python socket module.
Create a TCP socket.
Identify the purpose of the AF_INET parameter.
Identify the purpose of the SOCK_STREAM parameter.

Exercise 2: Server Configuration

Change the server port from 5555 to 6000.
Update the client configuration.
Run the application again.
Observe what happens when the ports do not match.

Exercise 3: Multiple Clients
Connect at least three clients.
Give each client a different username.
Exchange messages.
Observe how the server handles multiple connections.

Exercise 4: Client Disconnection
Connect two clients.
Disconnect one client.
Observe the server output.
Explain how the server detects a disconnected client.

Exercise 5: Network Communication
Run the server on one computer and connect a client from another computer on the same local network.
Use the server computer's local IP address instead of 127.0.0.1.
Ensure both computers can communicate over the network and that the server port is permitted by the firewall.

## Assessment Questions

Answer the following questions to demonstrate your understanding.

What is socket programming?
What is the difference between TCP and UDP?
Why is TCP described as connection-oriented?
What is the purpose of the bind() method?
What is the purpose of the listen() method?
What happens when a client calls connect()?
Why do we use threading in this application?
What is the purpose of the accept() method?
Why does the server need to maintain a list of connected clients?
What happens when a client disconnects unexpectedly?

## Challenge Activities

For students who want to explore further, implement the following enhancements.

Challenge	    Description
Challenge 1	    Display the number of connected users.
Challenge 2	    Display a list of online users.
Challenge 3	    Add timestamps to messages.
Challenge 4	    Implement private messaging.
Challenge 5	    Create separate chat rooms.
Challenge 6	    Add a graphical user interface using Tkinter.
Challenge 7	    Implement file sharing.
Challenge 8	    Secure the connection using TLS.

## Troubleshooting

Problem 1: Connection Refused
Possible cause: The server is not running.
Solution: Start server.py before starting the client.

Problem 2: Address Already in Use
Possible cause: Another application is using port 5555, or a previous server process is still active.
Solution: Stop the previous process or select another available port.

Problem 3: Client Cannot Connect
Possible cause: Incorrect server IP address or firewall restrictions.
Solution: Verify the server IP address, port, network connectivity, and firewall settings.

Problem 4: Messages Are Not Appearing
Possible cause: The server or client is not receiving or processing messages correctly.
Solution: Check the socket operations, terminal output, and client connection status.

## Important Networking Notes

This application is designed for educational purposes.
The initial implementation uses ordinary TCP communication without encryption or authentication.
For production applications, consider:

- TLS encryption.
- User authentication.
- Input validation.
- Message size limits.
- Proper connection cleanup.
- Secure message framing.
- Protection against unauthorized connections.

Also remember that TCP is a byte stream, not a message-oriented protocol. The newline delimiter used in this lesson provides a simple way to separate chat messages.

## What You Should Learn

After completing this project, you should understand how two or more computers can communicate through a network using TCP sockets.
You should also be able to explain the relationship between:

- IP addresses.
- Port numbers.
- TCP connections.
- Clients and servers.
- Socket programming.
- Multithreading.
- Message transmission.

These concepts provide a foundation for studying network programming, distributed systems, and real-time communication applications.

## Contributing

Students are encouraged to improve the project.
To contribute:

Fork the repository.
Clone your fork.
Create a new branch.
Implement your improvement.
Commit your changes.
Submit a pull request.

Example:

bash
git checkout -b add-private-messaging
git add .
git commit -m "Add private messaging feature"
git push origin add-private-messaging

## License

This project is distributed under the MIT License.
It may be used, modified, and distributed for educational and learning purposes.

## Acknowledgement

Developed as a practical learning project for my students studying computer networking and Python socket programming.

Happy Coding!

Learn. Build. Test. Improve.