Project Overview

This project implements a UDP Ping application using Python socket programming. It demonstrates how UDP datagram communication works between a client and a server.

The client sends 10 ping messages to the server, waits for a response, calculates the Round Trip Time (RTT), and identifies packets that are lost or do not receive a response within one second.

The server simulates network packet loss by randomly dropping incoming packets.

Objectives

Understand UDP socket communication.

Create and use UDP sockets in Python.

Send and receive datagram packets.

Implement socket timeout handling.

Calculate Round Trip Time (RTT).

Calculate packet loss rate.

Determine minimum, maximum, and average RTT.

Technologies Used

Python 3.14.3

Python socket module

Python time module

Python random module

Visual Studio Code

Project Structure

Deliverable-3-UDP-Pinger-Lab/
│
├── UDPPingerServer.py
├── UDPPingerClient.py
└── README.md

How to Run the Project

1. Start the UDP Server

Open a terminal and execute:

python3 UDPPingerServer.py

The server listens on UDP port 12000.

2. Run the UDP Client

Open a second terminal and execute:

python3 UDPPingerClient.py

The client sends 10 ping messages to the server using localhost (127.0.0.1).

Client Functionality

The client performs the following operations:

Creates a UDP socket.

Sets a one-second socket timeout.

Sends 10 ping messages containing a sequence number and timestamp.

Receives and displays server responses.

Calculates RTT for successful responses.

Displays a timeout message when no response is received.

Calculates packet loss percentage.

Displays minimum, maximum, and average RTT.

RTT and Packet Loss Calculations

Round Trip Time (RTT):

RTT measures the time taken for a ping message to travel from the client to the server and for the response to return.

Packet Loss Rate:

Packet loss is calculated using:

Packet Loss (%) = (Packets Lost / Packets Sent) × 100

RTT Statistics:

The client calculates the minimum, maximum, and average RTT using successful responses only.

Testing Results

During one test run:

Packets sent: 10

Packets received: 5

Packets lost: 5

Packet loss: 50%

RTT measurements:

Minimum RTT: 0.000110 seconds

Maximum RTT: 0.000942 seconds

Average RTT: 0.000316 seconds

The results vary between executions because the server simulates random packet loss.

Conclusion

This project demonstrates UDP communication through a client-server application. It provides practical experience with datagram sockets, timeout handling, RTT measurement, and packet loss analysis.