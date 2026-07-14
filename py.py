import time 
import sys  

print("\nsong playing : howa brouhah sauvage .\n")
lyrics = [
    " \n ja li ydrbni .\n  " , 
    " \n 3la l brossa we chichware .\n " , 
    " \n nibghik Ana  .\n " , 
    " \n n3x9 fik ana .\n " , 
    "  \n yaaaa li bgha x3re l sfre we y3tih sibrrr  .\n ", 
    "  \n fini fini ...  by @e9.d4 and tik tok : i9.a70  .\n" 
]
timing = [0.4 , 0.5 , 0.3 , 0.4 , 0.5 , 0.3  ]
typing_speed = 0.08
for line,delay in zip(lyrics,timing): 
    for char in line :
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(typing_speed)
print()
time.sleep(delay)