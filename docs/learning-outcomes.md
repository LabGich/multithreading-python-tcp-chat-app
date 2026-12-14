## TCP Chat Application – Learning Outcomes

# Introduction

This document outlines the knowledge, skills, and competencies students should acquire after completing the TCP Chat Application practical project.
The project introduces students to network programming using Python sockets and the TCP transport protocol.

## General Learning Outcome

By the end of this practical lesson, students should be able to design, implement, test, and explain a basic multi-client chat application using TCP socket programming in Python.

## Specific Learning Outcomes

Upon successful completion, students should be able to:

A. Knowledge and Understanding
Students should be able to:
- Define socket programming.
- Explain the concept of computer network communication.
- Describe the client-server architecture.
- Explain the role of TCP in network communication.
- Differentiate between TCP and UDP.
- Identify the purpose of IP addresses and port numbers.
- Explain the importance of threading in network applications.

B. Practical Programming Skills
Students should be able to:
- Import and use Python's socket module.
- Create a TCP socket.
- Configure a server using an IP address and port number.
- Bind a socket to a network interface.
- Listen for incoming client connections.
- Accept client connections.
- Establish connections from client applications.
- Send and receive network data.
- Implement basic message broadcasting.
- Use threads to handle multiple client connections.

C. Testing and Troubleshooting Skills
Students should be able to:
- Run a TCP server.
- Connect multiple clients.
- Test communication between clients.
- Identify common connection errors.
- Troubleshoot incorrect IP addresses and port numbers.
- Ex6plain how client disconnections are handled.

## Expected Competencies

Competency	Expected Achievement
Networking fundamentals	Understand TCP and client-server communication.
Socket programming	Create basic network applications.
Python programming	Apply functions, loops, modules, and threading.
Network configuration	Configure IP addresses and ports.
Problem-solving	Identify and resolve common network errors.
Application development	Build a working multi-client chat application.

## Practical Learning Activities

Students should complete the following activities:
- Activity	Learning Focus
- Create a TCP server	Socket creation and server configuration.
- Create a TCP client	Client-server connectivity.
- Connect two clients	Establishing TCP connections.
- Exchange messages	Data transmission and reception.
- Connect multiple clients	Concurrent communication.
- Disconnect clients	Connection management.
- Change the server port	Network configuration.
- Test across two computers	Local area network communication.

## Assessment Criteria

Students will be assessed based on their ability to implement and explain the application.
Suggested assessment weighting:

Assessment Area	                            Marks
Understanding TCP and socket programming	15
Server implementation	                    20
Client implementation	                    20
Multiple-client communication	            15
Testing and troubleshooting	                15
Code explanation and documentation	        15
Total	                                    100

## Assessment Questions

Students should answer the following questions:
- What is a socket?
- What is the difference between TCP and UDP?
- Why does a TCP server need to listen for connections?
- What is the function of the bind() method?
- What is the difference between sendall() and recv()?
- Why is threading important in this application?
- What happens when a client disconnects?
- Why does the server need to track connected clients?
- What is the role of an IP address?
- What is the purpose of a port number?

## Extension and Independent Learning

Students who successfully complete the basic application should explore additional features:
- Implement private messaging.
- Add timestamps to chat messages.
- Display connected users.
- Create multiple chat rooms.
- Implement user authentication.
- Develop a graphical interface using Tkinter.
- Implement secure communication using TLS.

## Evidence of Learning

Students should submit:
- Completed server.py source code.
- Completed client.py source code.
- A screenshot showing the server running.
- Screenshots showing at least two clients exchanging messages.
- Answers to the assessment questions.
- A short explanation of how the application works.

## Completion Requirements

A student is considered to have completed the practical successfully when they can:
- Run the TCP server without errors.
- Connect at least two clients.
- Exchange messages between connected clients.
- Explain how the server receives and broadcasts messages.
- Demonstrate basic troubleshooting.
- Explain the purpose of the major socket methods.

## Final Expected Outcome

Students should leave this practical with a foundational understanding of TCP networking and the ability to develop simple client-server applications using Python.
The skills acquired provide a foundation for more advanced topics, including:
- Network application development.
- Distributed computing.
- Client-server systems.
- Real-time communication.
- Network security.

Learning principle: Understand the concept, write the code, test the connection, and explain the result.