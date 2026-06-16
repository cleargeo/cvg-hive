import base64  
c1 = base64.b64encode(b'hello world').decode()  
open(r'C:\Users\AlexZelenski\Desktop\cvg_hive_sdk\_b64out.txt','w').write(c1)  
