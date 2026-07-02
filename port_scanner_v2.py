import socket
ip = input("Enter ip address: ")
start_port =int(input("Enter start_port:"))
end_port = int(input("Enter end_port: "))
for port in range (start_port,end_port +1):
    s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    result =s.connect_ex((ip,port))
    if result ==0:
      print("open")
      with open("open_port.txt","a") as file:
         file.write(f"port {port} open\n")
         print(f"port {port} open")
         open_port =0
         open_port =+1
         print("Total open_ports",open_port)
    else:
       print("close")
    