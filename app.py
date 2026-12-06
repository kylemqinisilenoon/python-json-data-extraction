# Store ten sample records as a list of dictionaries
data = [
    {"type": "general", "setup": "What's orange and sounds like a parrot?", "punchline": "A Carrot.", "id": 272},
    {"type": "general", "setup": "What do you call an Argentinian with a rubber toe?", "punchline": "Roberto", "id": 221},
    {"type": "general", "setup": "What time did the man go to the dentist?", "punchline": "Tooth hurt-y.", "id": 265},
    {"type": "dad", "setup": "Why do fathers take an extra pair of socks when they go golfing?", "punchline": "In case they get a hole in one!", "id": 385},
    {"type": "general", "setup": "What's the best thing about elevator jokes?", "punchline": "They work on so many levels.", "id": 274},
    {"type": "general", "setup": "How does a French skeleton say hello?", "punchline": "Bone-jour.", "id": 134},
    {"type": "general", "setup": "What did Romans use to cut pizza before the rolling cutter was invented?", "punchline": "Lil Caesars.", "id": 166},
    {"type": "programming", "setup": "A programmer puts two glasses on his bedside table before going to sleep.", "punchline": "A full one, in case he gets thirsty, and an empty one, in case he doesn't.", "id": 370},
    {"type": "general", "setup": "Where does Batman go to the bathroom?", "punchline": "The batroom.", "id": 295},
    {"type": "general", "setup": "Two guys walk into a bar . . .", "punchline": "The first guy says \"Ouch!\" and the second says \"Yeah, I didn't see it either.\"", "id": 372}
]

# Extract one dictionary from the list
joke = data[2]

# Display the extracted dictionary
print(joke)

# Display individual values
print("Type:", joke["type"])
print("Setup:", joke["setup"])
print("Punchline:", joke["punchline"])
print("ID:", joke["id"])
