def main():
    folks = ["Mario", "Yoshi", "Daisy", "Luigi"]
    for name in folks:
        print(writeLetter(name, "Princesse Peach"))

def writeLetter(recivier, sender):
    return f"""
    +~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+
        Dear {recivier},

        You are cordially invited to a hall at 
        Peach's Castle this evening, 7:00 PM.

        Sincerely,
        {sender}
    +~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+
    """

main()