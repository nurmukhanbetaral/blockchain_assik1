from my_hash_module import my_hash


def merkle_root_synthetic(records):
    if not records:  
        return my_hash("") 

    level = [my_hash(r).lower() for r in records]  

    while len(level) > 1: 
        if len(level) % 2 == 1:  
            level.append(level[-1]) 

        next_level = []  
        for i in range(0, len(level), 2):
            combined = level[i] + level[i + 1] 
            next_level.append(my_hash(combined).lower()) 
        level = next_level

    return level[0] 


def merkle_proof_synthetic(records, index):   
    if not records or index < 0 or index >= len(records): 
        return []  

    level = [my_hash(r).lower() for r in records] 
    proof = []  
    idx = index  

    while len(level) > 1: 
        if len(level) % 2 == 1: 
            level.append(level[-1])  

        if idx % 2 == 0:  
            sibling = level[idx + 1]  
            proof.append((sibling, "right"))  
        else:
            sibling = level[idx - 1]
            proof.append((sibling, "left")) 

        next_level = []  
        for i in range(0, len(level), 2): 
            next_level.append(my_hash(level[i] + level[i + 1]).lower())  
        level = next_level 
        idx //= 2 

    return proof 


def verify_merkle_proof_synthetic(record, proof, expected_root): 
    current_hash = my_hash(record).lower() 
    for sibling_hash, side in proof:
        if side == "right":  
            current_hash = my_hash(current_hash + sibling_hash).lower() 
        else: 
            current_hash = my_hash(sibling_hash + current_hash).lower()  
    return current_hash == expected_root.lower() 