#! /usr/bin/python3

import socket

ports = [21, 22, 25, 3306, 443]

for port in ports:
s =socket.socket()

print('This Is the Banner for the port')
print(port)

s.connect (("192.168.80.128", port))
answer = s.recv (1024)

print(answer)

s.close()
