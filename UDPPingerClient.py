import socket
import time


serverName = '127.0.0.1'
serverPort = 12000


clientSocket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

clientSocket.settimeout(1)


rtt_list = []


packets_sent = 0
packets_received = 0


for sequence_number in range(1, 11):

    sendTime = time.time()
    startTime = time.perf_counter()

    message = f"Ping {sequence_number} {sendTime}"

    try:
        
        clientSocket.sendto(
            message.encode('ascii'),
            (serverName, serverPort)
        )

        packets_sent += 1

       
        response, serverAddress = clientSocket.recvfrom(1024)

      
        endTime = time.perf_counter()
        rtt = endTime - startTime

        packets_received += 1
        rtt_list.append(rtt)

        print(f"Reply from server: {response.decode('ascii')}")
        print(f"RTT: {rtt:.6f} seconds\n")

    except socket.timeout:
        
        print(f"Ping {sequence_number}: Request timed out\n")


clientSocket.close()


packets_lost = packets_sent - packets_received
packet_loss = (packets_lost / packets_sent) * 100


print("======= PING STATISTICS =======")
print(f"Packets sent: {packets_sent}")
print(f"Packets received: {packets_received}")
print(f"Packets lost: {packets_lost}")
print(f"Packet loss: {packet_loss:.2f}%")


if rtt_list:
    print("\n======= RTT STATISTICS =======")
    print(f"Minimum RTT: {min(rtt_list):.6f} seconds")
    print(f"Maximum RTT: {max(rtt_list):.6f} seconds")
    print(f"Average RTT: {sum(rtt_list) / len(rtt_list):.6f} seconds")
else:
    print("\nNo successful responses. RTT statistics unavailable.")
