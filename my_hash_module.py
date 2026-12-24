FNV_OFFSET_BASIS_borrowed = 0xcbf29ce484222325  
FNV_PRIME_borrowed = 0x100000001b3 
MASK_64_borrowed = 0xFFFFFFFFFFFFFFFF 


def my_hash(data): 
    if isinstance(data, str): 
        raw = data.encode("utf-8")  
    else: 
        raw = data  

    h = FNV_OFFSET_BASIS_borrowed 
    for byte in raw: 
        h = h ^ byte  
        h = (h * FNV_PRIME_borrowed) & MASK_64_borrowed

    return f"{h:016x}" 


def avalanche_effect_borrowed(text1, text2):  
    h1 = int(my_hash(text1), 16)  
    h2 = int(my_hash(text2), 16)  
    return bin(h1 ^ h2).count("1") 


if __name__ == "__main__": 
    print('""    ->', my_hash(""))  
    print('"abc" ->', my_hash("abc"))  
    changed = avalanche_effect_borrowed("hello", "hEllo")  
    print(f"Avalanche effect ('hello' vs 'hEllo'): {changed} / 64 bits changed")  