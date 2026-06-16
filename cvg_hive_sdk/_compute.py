import base64,os 
base=r'C:\Users\AlexZelenski\Desktop\cvg_hive_sdk' 
NL=chr(10) 
Q=chr(34) 
TQ=3*Q 
contents = {} 
init_lines=[TQ,'CVG Hive SDK - Post-Quantum Secured Distributed Intelligence Mesh','Version: 1.0.0','Author: Clearview Geographic LLC','License: MIT',TQ,'from .client import HiveClient','from .node import HiveNode','from .crypto import PQCKeyPair','','__version__ = '+Q+'1.0.0'+Q,'__author__ = '+Q+'Clearview Geographic LLC'+Q,'__all__ = ['+Q+'HiveClient'+Q+', '+Q+'HiveNode'+Q+', '+Q+'PQCKeyPair'+Q+']',''] 
contents['__init__.py']=NL.join(init_lines) 
