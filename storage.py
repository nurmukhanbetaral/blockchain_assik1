import json  
import os 
import time 
from my_hash_module import my_hash
from merkle import merkle_root_synthetic


def compute_block_hash_suggested(header):  
    
    header_str = json.dumps(header, sort_keys=True)  
    return my_hash(header_str).lower() 


def create_genesis_block_suggested():  
    
    records = ["Genesis block - assisted by Gemini"] 
    header = {  
        "index": 0,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "previous_hash": "0",  
        "merkle_root": merkle_root_synthetic(records),  
        "miner": "system",
        "nonce": 0,
    } 
    return {  
        "header": header,  
        "records": records, 
        "hash": compute_block_hash_suggested(header), 
    } 


def load_chain_suggested(filename="chain.json"): 
    if not os.path.exists(filename): 
        data = {  
            "chain": [create_genesis_block_suggested()],  
            "pending": [], 
        }  
        save_chain_suggested(data, filename)  
        return data 

    with open(filename, "r", encoding="utf-8") as f: 
        return json.load(f)  


def save_chain_suggested(data, filename="chain.json"):
    with open(filename, "w", encoding="utf-8") as f: 
        json.dump(data, f, indent=2, ensure_ascii=False) 