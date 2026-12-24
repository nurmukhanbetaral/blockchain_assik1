# Blockchain Technologies 1: Assignment 1

Simple Bitcoin-style blockchain implemented in Python with a custom hash function, Merkle tree, basic Proof of Work mining, chain verification, and a console client supporting multiple miners sharing a single JSON file.

### Files Containing Machine-Generated Lines
- `my_hash_module.py` (reference code marked with `_borrowed` / `# borrowed` — replace with your own implementation before final submission)
- `merkle.py` (`_synthetic` / `# synthetic`)
- `storage.py` (`_suggested` / `# suggested`)
- `mining.py` (`gen_` / `# generated`)
- `verify.py` (`_neural` / `# neural`)
- `main.py` (`auto_` / `# auto`)

## Project Structure

- `my_hash_module.py` — Custom 64-bit FNV-1a hash function (separate module, no cryptographic libraries used).
- `merkle.py` — Merkle tree root calculation, Merkle proof generation, and Merkle proof verification (uses `my_hash_module.py`). Named with `_synthetic` suffix where AI-generated code is used.
- `storage.py` — Block structure, genesis block creation, and reading/writing the shared `chain.json` file.
- `mining.py` — Simple Proof of Work mining (searches for a `nonce` so the block hash starts with `00`).
- `verify.py` — Full blockchain verification from the genesis block to the latest block.
- `main.py` — Console client interface allowing multiple miner windows to interact with the same `chain.json` file.
- `PROMPTS.md` — Log of prompts asked to AI tools during development.
- `test_blockchain.py` — Basic tests for hash function, Merkle tree, mining, and verification.

## Hash Algorithm & Known Limits

- **Chosen algorithm:** 64-bit **FNV-1a** (`offset basis = 0xcbf29ce484222325`, `prime = 0x100000001b3`).
- **Known limits:**
  - FNV-1a is a fast non-cryptographic hash function designed for hash tables, not security.
  - It is not collision-resistant and is vulnerable to reversal/brute-force attacks on short inputs.
  - Transactions have no digital signatures, keys, or balance checks (those are not required in Assignment 1).
  - No networking or concurrent write locking between clients pressing "Mine" at the exact same moment.

## How to Run

1. Make sure Python 3 is installed.
2. Open a terminal in the project folder.
3. To test the hash function and avalanche effect:
   ```bash
   python my_hash_module.py
