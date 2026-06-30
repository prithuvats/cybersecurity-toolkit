import subprocess
import socket



class Input:
    @staticmethod
    def inputs(target,cidr):
        cidr=int(cidr)
        hostrange=2**(32-cidr)
        octates=target.split(".")
        
        
#most important thing the subnetmask
        hostbits=32-cidr
        subnetmask=(0xFFFFFFFF << hostbits) & 0xFFFFFFFF
        subnetfirstoct=(subnetmask>>24)&255
        subnetsecondoct=(subnetmask>>16)&255
        subnetthirdoct=(subnetmask>>8)&255
        subnetfourthoct=(subnetmask>>0)&255
        
        
        
        networkaddress=str(str(int(octates[0])&subnetfirstoct)+"."+str(int(octates[1])&subnetsecondoct)+"."+str(int(octates[2])&subnetthirdoct)+"."+str(int(octates[3])&subnetfourthoct))
        networkaddressparts=networkaddress.split(".")
        return hostrange,octates,networkaddressparts,hostbits 
        
        
        
        
        
        
class IP:
    @staticmethod
    def ip(networkaddressparts):
        
        ip=((int(networkaddressparts[0])<<24)|(int(networkaddressparts[1])<<16)|(int(networkaddressparts[2])<<8)|(int(networkaddressparts[3])))
        return ip


class IP_Generator:
    def __init__(self,ip,hostrange):
        self.ip=ip
        self.hostrange=hostrange
        
    def ip_generator(self):
        
        i=0
        self.iplist=[]
        while(i<self.hostrange-2):
            self.ip = self.ip+1
            firstoct=str(self.ip>>24&255)
            secondoct=str(self.ip>>16&255)
            thirdoct=str(self.ip>>8&255)
            fourthoct=str(self.ip>>0&255)
            storeip=firstoct+"."+secondoct+"."+thirdoct+"."+fourthoct
            self.iplist.append(storeip)          
            i +=1
        print(self.iplist)
        return self.iplist


class Host_buster:
    
    def host_buster(self,iplist):
        
        
        hostup_list=[]
        hostdown_list=[]
        unknown_or_filtered_list=[] #these ip will be tested from other protocols like arp and tcp udp using socekts and scpy
        
        for ip in iplist:
            
            ping=subprocess.run(['ping',str(ip),'-c','2','-W','2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL)
            
            result=ping.returncode
            print(f"ICMP protocol on Ip: {ip}\n and the returncode is : {result}")
            if(result == 0):
                hostup_list.append(str(ip))
            else:
                hostdown_list.append(str(ip))
                
          #making sockets boject for the tcpa nd udp protocol testing 
        TCP_ports = [20, 21, 22, 23, 25, 53, 67, 68, 69, 80, 110, 123, 143, 161, 389, 443, 445, 465, 514, 587, 636, 993, 995, 1433, 1521, 2049, 3306, 3389, 5432, 5900, 6379, 8080, 8443, 9000]
        print("TESTING ON TCP CONNECTIONS\n")
        for port in TCP_ports:
            for ip in hostdown_list:
                self.socktcp=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
                self.socktcp.settimeout(1)
                self.responce=self.socktcp.connect_ex((ip,port))
                print(f"Responce is :{self.responce} on ip {ip}")
                if(self.responce ==0):
                    hostup_list.append(ip)
                    hostdown_list.remove(ip)
                self.socktcp.close()
                 
        
        # common prots for teh udp protocols
        
        
        
        
        UDP_ports = [53, 67, 68, 69, 123, 137, 138, 161, 162, 500, 514, 520, 623, 1194, 1434, 1701, 1812, 1813, 1900, 4500, 5353, 5683]


         
        print("TESTING ON UDP CONNECTIONS\n")
        for port in UDP_ports:
            for ip in hostdown_list:
                self.sockudp=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
                self.sockudp.settimeout(0.5)
                self.sockudp.sendto(b"buffer",(ip,port))
                try :
                    self.responce,address=self.sockudp.recvfrom(1024)
                    hostup_list.append(ip)
                    hostdown_list.remove(ip)
                except ConnectionRefusedError:
                    hostup_list.append(ip)
                    hostdown_list.remove(ip)
                except socket.timeout:
                    unknown_or_filtered_list.append(ip)
                print(f"Responce is :{self.responce} on ip:{ip}")
                self.sockudp.close()
        return hostup_list,hostdown_list







#Taking input from the use and passing to the class meathods to generate the up hosts//
target=input("enter the ip of the target")
cidr=input("Enter the cidr")

hostrange,octates,networkaddressparts,hostbits=Input.inputs(target,cidr)


ip=IP.ip(networkaddressparts)

iplist=IP_Generator(ip,hostrange).ip_generator()
hostobj=Host_buster()
hostup_list,hostdown_list=hostobj.host_buster(iplist)

print(f"HOST UP : {hostup_list} \nHOST DOWN : {hostdown_list}")











