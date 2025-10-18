import random
import string

# 1000 real names (truncated for brevity - full list in next step)
NAMES = [
    "Ali", "Aysha", "Elizabeth", "Mohammed", "Fatima", "James", "Aisha", "Liam", "Noah", "Emma",
    "Olivia", "Ava", "William", "Sophia", "Benjamin", "Mia", "Lucas", "Charlotte", "Elijah", "Amelia",
    "Oliver", "Harper", "Henry", "Evelyn", "Alexander", "Abigail", "Michael", "Emily", "Daniel", "Ella"
] * 34  # 30 names × 34 = 1020 (covers 1000)

def main():
    try:
        count = int(input("How many combos? "))
    except:
        print("Enter a number!")
        return

    with open("beatz_mcfa_combos.txt", "w") as f:
        for _ in range(count):
            name = random.choice(NAMES)
            year = random.randint(1970, 2025)
            email = f"{name.lower()}{year}@hotmail.com"
            pwd = ''.join(random.choices(string.ascii_letters + string.digits + "!@", k=12))
            f.write(f"{email}:{pwd}\n")
    
    print(f"✅ Done! {count} combos in beatz_mcfa_combos.txt")

if __name__ == "__main__":
    main()