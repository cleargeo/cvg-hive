import os,base64  
base=r'C:\Users\AlexZelenski\Desktop\cvg_hive_sdk'  
os.makedirs(base,exist_ok=True)  
def w(n,b64):  
    p=os.path.join(base,n)  
    open(p,'wb').write(base64.b64decode(b64))  
    print(n,os.path.getsize(p),'bytes') 
