import hashlib
import json
from time import time

class Blockchain:

    def __init__(self):

        self.chain = []
        self.transactions = []
        self.voters = set()

        # Create Genesis Block
        self.create_block(proof=1, previous_hash='0')

    def create_block(self, proof, previous_hash):

        block = {
            'index': len(self.chain) + 1,
            'timestamp': str(time()),
            'transactions': self.transactions,
            'proof': proof,
            'previous_hash': previous_hash
        }

        # Clear transactions after block creation
        self.transactions = []

        self.chain.append(block)

        return block

    def get_previous_block(self):

        return self.chain[-1]

    def proof_of_work(self, previous_proof):

        new_proof = 1

        while True:

            hash_operation = hashlib.sha256(
                str(new_proof**2 - previous_proof**2).encode()
            ).hexdigest()

            if hash_operation[:4] == '0000':
                return new_proof

            new_proof += 1

    def hash(self, block):

        encoded_block = json.dumps(
            block,
            sort_keys=True
        ).encode()

        return hashlib.sha256(encoded_block).hexdigest()

    def add_vote(self, voter, candidate):

        # Prevent duplicate voting
        if voter in self.voters:

            print("\n❌", voter, "has already voted!")
            return False

        self.transactions.append({
            'voter': voter,
            'candidate': candidate
        })

        self.voters.add(voter)

        print("\n✅ Vote added successfully!")

        return True

    def mine_block(self):

        previous_block = self.get_previous_block()

        previous_proof = previous_block['proof']

        proof = self.proof_of_work(previous_proof)

        previous_hash = self.hash(previous_block)

        self.create_block(proof, previous_hash)

        print("\n⛏️ Block mined successfully!")

    def display_results(self):

        results = {}

        for block in self.chain:

            for vote in block['transactions']:

                candidate = vote['candidate']

                if candidate in results:
                    results[candidate] += 1
                else:
                    results[candidate] = 1

        print("\n📊 FINAL VOTING RESULTS\n")

        for candidate, count in results.items():

            print(candidate, ":", count)


# ---------------- MAIN PROGRAM ----------------

blockchain = Blockchain()

# Authority Password
ADMIN_PASSWORD = "2915"

print("\n====== BLOCKCHAIN VOTING SYSTEM ======")

while True:
    print("\n1. Cast Vote")
    print("2. Show Results")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    # ---------------- CAST VOTE ----------------
    if choice == '1':

        voter = input("\nEnter Voter Name: ")

        print("\nChoose Candidate")
        print("1. Alice")
        print("2. Bob")
        print("3. Charlie")

        candidate_choice = input("\nEnter candidate number: ")

        if candidate_choice == '1':
            candidate = "Alice"

        elif candidate_choice == '2':
            candidate = "Bob"

        elif candidate_choice == '3':
            candidate = "Charlie"

        else:
            print("\n❌ Invalid Candidate Choice!")
            continue

        vote_added = blockchain.add_vote(voter, candidate)

        # Automatically mine block after successful vote
        if vote_added:
            blockchain.mine_block()

    # ---------------- SHOW RESULTS ----------------
    elif choice == '2':

        password = input("\nEnter Authority Password: ")

        if password == ADMIN_PASSWORD:

            print("\n✅ Access Granted")
            blockchain.display_results()

        else:

            print("\n❌ Access Denied!")

    # ---------------- EXIT ----------------
    elif choice == '3':

        print("\n✅ Voting Process Completed!")
        break

    else:
        print("\n❌ Invalid Choice!")