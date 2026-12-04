import random
import hashlib
import hmac
import base64
fa1 = input("What is the decription key? ")
fa2 = input("What is the passcode? ")
digest = hmac.new(fa1.encode(), msg=fa2.encode(), digestmod=hashlib.md5).digest()
signature = base64.b64encode(digest).decode()
##print(signature)
if signature == "c4/MgBBqZVYgf0ekJrRdEQ==":
    print("Your in!")
else:
    print("Sorry, wrong. Stop trying to beat it, you hacker!")