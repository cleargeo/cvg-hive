import base64,os 
base=r'C:\Users\AlexZelenski\Desktop\cvg_hive_sdk' 
NL=chr(10)  
Q=chr(34)  
TQ=3*Q  
LB=chr(123)  
RB=chr(125)  
CO=chr(58)  
PI=chr(124) 
files={} 
files['__init__.py']=NL.join([TQ,'CVG Hive SDK - Post-Quantum Secured Distributed Intelligence Mesh','Version: 1.0.0','Author: Clearview Geographic LLC','License: MIT',TQ,'from .client import HiveClient','from .node import HiveNode','from .crypto import PQCKeyPair','','__version__ = '+Q+'1.0.0'+Q,'__author__ = '+Q+'Clearview Geographic LLC'+Q,'__all__ = ['+Q+'HiveClient'+Q+', '+Q+'HiveNode'+Q+', '+Q+'PQCKeyPair'+Q+']','']) 
_cl=[] 
_cl.append(TQ+'CVG Hive Client - Connect to the CVG Hive mesh.'+TQ) 
_cl.append('import json\nimport urllib.request\nimport urllib.error\nfrom typing import Optional, Dict, Any\n\n\nSTARGATE_URL = '+Q+'https://stargate.cleargeo.tech'+Q+'\nDEFAULT_QUEEN = '+Q+'10.10.10.255'+Q+'\nDEFAULT_PORT = 5343') 
