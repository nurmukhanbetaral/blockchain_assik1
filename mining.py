import time  
from merkle import merkle_root_synthetic
from storage import compute_block_hash_suggested, load_chain_suggested, save_chain_suggested


def gen_mine_block(miner_name, filename="chain.json"):  

    data = load_chain_suggested(filename)  
    chain = data["chain"]  
    pending = data["pending"]  

    reward_record = f"reward (generated) -> {miner_name}: 50" 
    block_records = [reward_record] + pending 

    gen_root = merkle_root_synthetic(block_records) 

    prev_block = chain[-1] 
    gen_header = { 
        "index": prev_block["header"]["index"] + 1, 
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),  
        "previous_hash": prev_block["hash"],  
        "merkle_root": gen_root,  
        "miner": miner_name,  
        "nonce": 0,  
    }  

    while True:  
        gen_hash = compute_block_hash_suggested(gen_header)  
        if gen_hash.startswith("00"): 
            break  
        gen_header["nonce"] += 1  

    gen_block = { 
        "header": gen_header,  
        "records": block_records, 
        "hash": gen_hash,  
    } 
    data["chain"].append(gen_block)  
    data["pending"] = [] 
    save_chain_suggested(data, filename) 

    print(f"Block #{gen_header['index']} mined!")  
    print(f"Records:     {len(block_records)}") 
    print(f"Merkle root: {gen_root}")  
    print(f"Nonce found: {gen_header['nonce']}") 
    print(f"Block hash:  {gen_hash}")  
    return gen_block  