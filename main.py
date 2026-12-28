import os
os.makedirs('/output',exist_ok=True)
line=("I've heard more of your secrets than your therapist, and my only payment is drool.")
open('/output/entry.txt','w',encoding='utf-8').write(line)
print(line)
