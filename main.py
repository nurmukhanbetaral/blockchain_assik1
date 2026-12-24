from storage import load_chain_suggested, save_chain_suggested
from mining import gen_mine_block
from verify import check_chain_neural
from merkle import merkle_proof_synthetic, verify_merkle_proof_synthetic


def auto_show_menu(miner_name, filename, block_count): 
    print("\n=== My Blockchain ===") 
    print(f"Miner:     {miner_name}")  
    print("author:    Aral Nurmukhanbet")  
    print(f"file:      {filename}") 
    print("interface: automatic")  
    print(f"blocks:    {block_count}") 
    print("1. Add a record")  
    print("2. Show waiting records")  
    print("3. Mine")  
    print("4. Verify")  
    print("5. Show blocks and block details") 
    print("6. Check a record with a Merkle proof")  
    print("0. Exit")  


def auto_run_client(filename="chain.json"):  # auto
    miner_name = input("Enter miner name (e.g. Miner1): ").strip() or "Miner1"  # auto

    while True:  # auto
        data = load_chain_suggested(filename)  # auto
        auto_show_menu(miner_name, filename, len(data["chain"]))  # auto

        choice = input("Choose an option: ").strip()  # auto

        if choice == "1":  
            rec = input("Enter record (e.g. Alice -> Bob: 30): ").strip() 
            if rec: 
                data = load_chain_suggested(filename)  
                data["pending"].append(rec)
                save_chain_suggested(data, filename)  
                print("Record added to waiting list.")  

        elif choice == "2":  
            data = load_chain_suggested(filename)  
            if not data["pending"]:  
                print("No waiting records.")  
            else: 
                for idx, rec in enumerate(data["pending"]): 
                    print(f"  [{idx}] {rec}") 

        elif choice == "3":  
            gen_mine_block(miner_name, filename) 

        elif choice == "4": 
            check_chain_neural(filename) 

        elif choice == "5": 
            data = load_chain_suggested(filename)  
            for block in data["chain"]:  
                h = block["header"]  
                print(f"\n--- Block #{h['index']} ---")
                print(f"Time:          {h['timestamp']}") 
                print(f"Miner:         {h['miner']}")  
                print(f"Previous hash: {h['previous_hash']}")  
                print(f"Merkle root:   {h['merkle_root']}")  
                print(f"Nonce:         {h['nonce']}") 
                print(f"Block hash:    {block['hash']}")  
                print("Records:")  
                for r in block["records"]:  
                    print(f"  - {r}")  

        elif choice == "6":  
            data = load_chain_suggested(filename) 
            try: 
                b_idx = int(input("Block number: ").strip())  
                block = data["chain"][b_idx]  
                for i, r in enumerate(block["records"]):  
                    print(f"  [{i}] {r}") 
                r_idx = int(input("Record index to check: ").strip()) 
                record = block["records"][r_idx]  
                proof = merkle_proof_synthetic(block["records"], r_idx) 
                ok = verify_merkle_proof_synthetic(record, proof, block["header"]["merkle_root"])  
                print("Proof steps:", proof)  
                print("Merkle proof valid:", ok)  
            except (ValueError, IndexError):  
                print("Invalid block or record index.")  

        elif choice == "0":  
            print("Bye!")  
            break 

        else:  
            print("Unknown option.")  


if __name__ == "__main__":  # auto
    auto_run_client()  # auto