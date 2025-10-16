import hashlib
import time
import json

class Block:
    def __init__(self, index, transactions, timestamp, previous_hash):
        self.index = index
        self.transactions = transactions
        self.timestamp = timestamp
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = json.dumps({
            "index": self.index,
            "transactions": self.transactions,
            "timestamp": self.timestamp,
            "previous_hash": self.previous_hash
        }, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
        self.difficulty = 2  # Proof of Work zorluğu
        self.pending_transactions = []

    def create_genesis_block(self):
        return Block(0, [], time.time(), "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, transactions):
        new_block = Block(len(self.chain), transactions, time.time(), self.get_latest_block().hash)
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)
        self.pending_transactions = []

    def add_transaction(self, sender, receiver, amount):
        self.pending_transactions.append({
            "sender": sender,
            "receiver": receiver,
            "amount": amount
        })

    def mine_pending_transactions(self, miner_address):
        self.add_block(self.pending_transactions)
        print(f"Blok başarıyla kazıldı! Ödül: {miner_address}")

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i-1]

            if current_block.hash != current_block.calculate_hash():
                print("Geçersiz hash!")
                return False
            if current_block.previous_hash != previous_block.hash:
                print("Zincir kırık!")
                return False
        return True

    def mine_block(self, block):
        while block.hash[:self.difficulty] != "0" * self.difficulty:
            block.nonce += 1
            block.hash = block.calculate_hash()
        print(f"Blok kazıldı: {block.hash}")

# Örnek kullanım
if __name__ == "__main__":
    mycoin = Blockchain()

    # İşlem ekleme
    mycoin.add_transaction("Alice", "Bob", 50)
    mycoin.add_transaction("Bob", "Charlie", 30)

    # Bloku kazma
    mycoin.mine_pending_transactions("Miner1")

    # Zinciri kontrol etme
    print("Zincir geçerli mi?", mycoin.is_chain_valid())

    # Zinciri yazdırma
    for block in mycoin.chain:
        print(f"Blok #{block.index} - Hash: {block.hash}")