# Outer loop: rows 1–10
for i in range(1, 11):
# Inner loop: columns 1–10
    for n in range(1,11):
        print (i*n , end="\t")
    print()
print ("END")