from merkle import merkle_root_synthetic
from storage import compute_block_hash_suggested, load_chain_suggested


def check_chain_neural(filename="chain.json"):  
    data = load_chain_suggested(filename)  
    chain = data["chain"] 

    if not chain: 
        print("Blockchain is empty (neural)") 
        return False 

    for i, block in enumerate(chain):  
        header = block["header"]  
        records = block["records"]  
        saved_hash = block["hash"]  

        if header["index"] != i: 
            print(f"Block {header['index']}: wrong block index, expected {i} (neural)")  
            return False 

        if i > 0: 
            prev_hash = chain[i - 1]["hash"] 
            if header["previous_hash"] != prev_hash:
                print(f"Block {i}: wrong previous block hash (neural)") 
                return False 

        recalc_root = merkle_root_synthetic(records)  
        if header["merkle_root"] != recalc_root:  
            print(f"Block {i}: wrong Merkle root (neural)") 
            return False  

        recalc_hash = compute_block_hash_suggested(header)  
        if saved_hash != recalc_hash:  
            print(f"Block {i}: wrong block hash (neural)")  
            return False  
        if i > 0 and not saved_hash.startswith("00"): 
            print(f"Block {i}: hash does not start with 00 (neural)")  
            return False 

    print("Blockchain is valid (neural)")  
    return True 