# Assignment 2 - Operation Hydra
Phishing, spoofing and financial fraud investigation. Ayush Tiwari, 2301730150. All data is fictional (classroom simulation).

| File | What it is |
|---|---|
| evidence/email_headers.txt | Headers of the phishing email |
| evidence/browser_history.csv | Victim PC history showing the fake login page |
| evidence/signin_audit.csv | Mailbox sign-in and audit log with the attacker activity |
| evidence/bank_transactions.csv | RTGS payment and mule transfers |
| evidence/domain_analysis.md | Notes on the fake domain |
| scripts/header_check.py | Checks SPF, DKIM, DMARC, look-alike domain and Reply-To mismatch |
| scripts/signin_anomaly.py | Flags foreign sign-ins and hidden inbox rules |
| scripts/hash_generator.py | SHA-256 of every evidence file |
| hashes/hash_values.txt | Output of hash_generator.py |

Run: `python scripts/header_check.py`, `python scripts/signin_anomaly.py`
