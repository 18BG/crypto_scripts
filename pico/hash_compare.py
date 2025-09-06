import hashlib

target_hash = "5e430342a6d9b440432bd56bced3a2ebab18fd02e774a3dc43776afe03ecd5c9"

def hash_string(s):
    return hashlib.sha256(s.encode()).hexdigest()

with open('cheese_list.txt','r') as file:
    cheeses = [line.strip() for line in file.readlines()]
    
for cheese in cheeses:
    transformed_cheese = "SQUEEXY" + cheese.lower().replace(" ", "_")
    hashed_cheese = hash_string(transformed_cheese)
    
    print(f"Trying cheese {transformed_cheese}")
    print(hashed_cheese)
    if hashed_cheese == target_hash:
        print(f"Match found! The secret is : {cheese}")
        break
else:
    print("No match found")
    