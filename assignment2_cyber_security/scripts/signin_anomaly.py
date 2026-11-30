import csv
for r in csv.DictReader(open("evidence/signin_audit.csv")):
    if r["event"]=="signin" and r["country"]!="IN": print("FOREIGN SIGN-IN:",r["timestamp"],r["ip"],r["country"])
    if r["event"]=="InboxRule": print("INBOX RULE:",r["timestamp"],r["detail"])
