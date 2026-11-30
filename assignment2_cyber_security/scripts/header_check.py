import re
t=open("evidence/email_headers.txt").read()
legit="kesaritextiles.example"
frm=re.search(r"From:.*<.*@(.+?)>",t).group(1)
rep=re.search(r"Reply-To:.*@(.+)",t).group(1).strip()
norm=frm.replace("I","l").replace("1","l").replace("0","o").lower()
for k in ("spf","dkim","dmarc"):
    print(k.upper(),re.search(k+r"=(\w+)",t).group(1))
print("From domain:",frm,"-> LOOKALIKE of "+legit if norm==legit and frm!=legit else "")
print("Reply-To domain:",rep,"-> MISMATCH" if rep!=frm else "")
