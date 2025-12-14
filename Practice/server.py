class Server:
    def __init__(self, serverId, IPAddress):
        self.serverId=serverId
        self.IPAddress=IPAddress
        self.status="offline"

    def start(self):
        self.status="online"
        print(f"Server {self.serverId} started")
        
    def stop(self):
        self.status="offline"
        print(f"Server {self.serverId} stopped")

    def restart(self):
        self.stop()
        self.start()
        print(f"Server {self.serverId} restarted")

    def update_status(self, new_status):
        self.status=new_status
        print(f"Server {self.serverId} status updated to {self.status}")

#Creating objects (instances) of the server class
server1=Server("SRV001","192.168.1.100")
server2=Server("SRV002","192.168.1.102")

print(server1.status)
server1.start()
server1.stop()
server1.restart()
server1.update_status("offline")
print("-------------------------------------------")

print(server2.status)
server2.start()
server2.restart()
server2.stop()
server2.update_status("offline")