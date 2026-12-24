import os  # [AI]
import json  # [AI]
import unittest  # [AI]

from my_hash_module import my_hash, avalanche_effect_borrowed  # [AI]
from merkle import (  # [AI]
    merkle_root_synthetic,  # [AI]
    merkle_proof_synthetic,  # [AI]
    verify_merkle_proof_synthetic,  # [AI]
)  # [AI]
from storage import load_chain_suggested  # [AI]
from mining import gen_mine_block  # [AI]
from verify import check_chain_neural  # [AI]

TEST_FILE_artificial = "test_chain_temp.json"  # [AI]


class TestBlockchain_generated(unittest.TestCase):  # [AI]
    def setUp(self):  # [AI]
        if os.path.exists(TEST_FILE_artificial):  # [AI]
            os.remove(TEST_FILE_artificial)  # [AI]

    def tearDown(self):  # [AI]
        if os.path.exists(TEST_FILE_artificial):  # [AI]
            os.remove(TEST_FILE_artificial)  # [AI]

    # --- Task 1: Hash function ---
    def test_hash_deterministic_artificial(self):  # [AI]
        self.assertEqual(my_hash(""), "cbf29ce484222325")  # [AI]
        self.assertEqual(my_hash("abc"), "e71fa2190541574b")  # [AI]
        self.assertEqual(my_hash("hello"), my_hash("hello"))  # [AI]
        self.assertNotEqual(my_hash("hello"), my_hash("hEllo"))  # [AI]

    def test_avalanche_effect_artificial(self):  # [AI]
        changed = avalanche_effect_borrowed("hello", "hEllo")  # [AI]
        self.assertGreater(changed, 0)  # [AI]

    # --- Task 2: Merkle tree & proof ---
    def test_merkle_single_and_multiple_artificial(self):  # [AI]
        self.assertEqual(merkle_root_synthetic(["only one"]), my_hash("only one").lower())  # [AI]
        root1 = merkle_root_synthetic(["a", "b"])  # [AI]
        root2 = merkle_root_synthetic(["a", "b", "c"])  # [AI]
        self.assertNotEqual(root1, root2)  # [AI]

    def test_merkle_proof_artificial(self):  # [AI]
        records = ["Alice -> Bob: 10", "Bob -> Carol: 5", "Carol -> Alice: 2"]  # [AI]
        root = merkle_root_synthetic(records)  # [AI]
        proof = merkle_proof_synthetic(records, 1)  # [AI]
        self.assertTrue(verify_merkle_proof_synthetic(records[1], proof, root))  # [AI]
        self.assertFalse(verify_merkle_proof_synthetic("Bob -> Carol: 999", proof, root))  # [AI]

    # --- Task 4: Mining (Proof of Work) ---
    def test_mining_pow_artificial(self):  # [AI]
        block = gen_mine_block("MinerTest", TEST_FILE_artificial)  # [AI]
        self.assertEqual(block["header"]["index"], 1)  # [AI]
        self.assertTrue(block["hash"].startswith("00"))  # [AI]
        self.assertIn("MinerTest", block["records"][0])  # [AI]

    # --- Task 5: Verification ---
    def test_verify_valid_and_tampered_artificial(self):  # [AI]
        gen_mine_block("Miner1", TEST_FILE_artificial)  # [AI]
        gen_mine_block("Miner2", TEST_FILE_artificial)  # [AI]
        self.assertTrue(check_chain_neural(TEST_FILE_artificial))  # [AI]

        data = load_chain_suggested(TEST_FILE_artificial)  # [AI]
        data["chain"][1]["records"][0] = "reward -> Hacker: 999999"  # [AI]
        with open(TEST_FILE_artificial, "w", encoding="utf-8") as f:  # [AI]
            json.dump(data, f, indent=2)  # [AI]

        self.assertFalse(check_chain_neural(TEST_FILE_artificial))  # [AI]


if __name__ == "__main__":  # [AI]
    unittest.main()  # [AI]
