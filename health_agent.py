def ask(question):
    response = input(question + " (yes/no): ").strip().lower()
    while response not in ["yes", "no"]:
        response = input("Please answer with 'yes' or 'no': ").strip().lower()
    return response == "yes"

def main():
    print("🤖 Welcome! I'm your simple Health Checker Agent.")
    print("I'll ask you a few questions and give you some advice.\n")

    tired = ask("Do you often feel tired?")
    irregular = ask("Do you have irregular periods?")
    acne = ask("Do you have frequent acne or oily skin?")
    weight = ask("Have you gained weight unexpectedly?")
    hair = ask("Are you noticing hair thinning or excess facial hair?")

    symptoms = sum([tired, irregular, acne, weight, hair])

    print("\n🩺 ANALYSIS:")
    if symptoms >= 3:
        print("⚠️ Based on your answers, you may want to consult a doctor for PCOS or hormonal check-up.")
    elif symptoms == 2:
        print("🟡 You show some mild symptoms. Keep monitoring your health and maintain a balanced lifestyle.")
    else:
        print("✅ You seem to be in good health. Keep it up!")

    print("\n🧠 Tip: Stay hydrated, sleep well, and follow a regular diet and workout routine.")

if __name__ == "__main__":
    main()
