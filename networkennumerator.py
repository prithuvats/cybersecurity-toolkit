import socket

class Inputs:
    def __init__(self, inputtype):
        self.inputtype = inputtype
        try:

            if self.inputtype == "1":
                self.target = input("Enter the URL:")
                self.target=socket.gethostbyname(self.target)
            elif self.inputtype == "2":
                self.target = input("Enter the IP: ")
            else:
                print("Enter the right choice")
                self.target = None
        except :
            print("ENTER THE RIGHT CHOIE")
    
    def inputs(self):
        print(self.target)
        return self.target


class PortInput:
    def port_input(self):
        s_port = int(input("Enter the starting of the port range example: 0 to 800\n"))
        l_port = int(input("Enter the ending of the port range example: 0 to 800\n"))

        return s_port, l_port
	    
	    
	    
	    
class Socekt_connection:
    def __init__(self,ip,s_port,l_port):
        self.ip = ip
        self.s_port=s_port
        self.l_port=l_port
    def connections(self):
        self.openport = []
        self.services={}

        for i in range(self.s_port,self.l_port):
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.settimeout(1.0)

            try:
                self.response = self.sock.connect_ex((str(self.ip), i))
                print(f"TESTING PORT NUMBERE :{i} on target ip: {self.ip}")

                if self.response == 0:
                    self.openport.append(i)
                    key=socket.getservbyport(i,'tcp')
                    self.services[i]=key
            
            except TimeoutError:
                pass

            self.sock.close()
        print(f"Target: {self.ip}\nOpen Ports:{self.openport}\nTotal Open Ports: {len(self.openport)}")
        print(f"\nServices are {self.services}")      
            
            
        return self.openport,self.services


inputtype = input("Enter the type of target (1: URL, 2: IP): ")


ip = Inputs(inputtype).inputs()

sport,lport=PortInput().port_input()

openports = Socekt_connection(ip,sport,lport).connections()

