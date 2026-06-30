import requests



		

class HTTP_ennumerator:


	def __init__(self,url):
		self.url=str(url)
	
	def http_ennumertor(self):
	    
	    self.r=requests.get(self.url)    
	    self.status=self.r.status_code
	    self.headers=self.r.headers
	    return self.status,self.headers
	    
	    
	    
	    
	    
url=input("Enter the url of teh tharget")
responces=HTTP_ennumerator(url).http_ennumertor()

print(responces)
