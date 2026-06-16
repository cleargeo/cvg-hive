import os  
base=r'C:\Users\AlexZelenski\Desktop\cvg_hive_sdk'  
os.makedirs(base,exist_ok=True)  
  
def w(name,content):  
    p=os.path.join(base,name)  
    open(p,'w',encoding='utf-8').write(content)  
    print(f'{name}: {os.path.getsize(p)} bytes') 
