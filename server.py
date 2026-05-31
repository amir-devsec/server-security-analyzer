
class Server:
    def __init__(self,ip,port,status):
        self.ip = ip
        self.port = port
        self._status = status
    @property
    def status(self):
        return self._status
    @status.setter
    def status(self,value):
        if value in ('online','offline'):
            self._status = value
        else:
            print('неверный статус')


    @staticmethod
    def is_valid_port(port):
        if 1<=port<=65535:
            return True
        else:
            return False
    @classmethod
    def from_string(cls,string):
        ip,port,status = string.split(':')
        return cls(ip,int(port),status)
    def is_safe(self):
        if self._status == 'online' and self.is_valid_port(self.port):
            return True
        return False
