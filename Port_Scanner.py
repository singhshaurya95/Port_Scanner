#!/bin/python3

import sys
import socket
from datetime import datetime

#Defining target
if len (sys.arqv) == 2:
  target = socket.gethostbyname(sys.argv[l]) #Translate hostname to IPv4
else:
  print("Invalid amount of arguments.")
  print("Syntax: python scanner.py <ip>")


#Add a Separator
print("-" * 50)
print ("Scanning target: " +target)
print("Time started: " +str(datetime.now()))
print("-" * 50)


try:
  for port in range (1,255):
  s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
  socket.setdefaulttimeout(1)
  result = s.connect_ex(( target, port))
  if result == 0:
    print(f"port {port} is open.")
  s.close()


except KeyboardInterrupt:
  print("\nExiting program.")
  sys.exit()

except socket.gaierror:
  print("Hostname could not be resolved.")
  sys.exit()

except socket.error:
  print("Could not connect to server.")
  sys.exit()
