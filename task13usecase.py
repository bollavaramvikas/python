import numpy as np

def coin_flip(n):
    outcomes = np.random.choice(['Heads', 'Tails'], size=n)
    unique, counts = np.unique(outcomes, return_counts=True)
    results = dict(zip(unique, counts))
    print("\nCoin Flip Results:")
    print(outcomes)
    print("Frequencies:", results)
    print("Probabilities:", {k: v/n for k, v in results.items()})


def dice_roll(n):
    outcomes = np.random.randint(1, 7, size=n)
    unique, counts = np.unique(outcomes, return_counts=True)
    results = dict(zip(unique, counts))
    print("\nDice Roll Results:")
    print(outcomes)
    print("Frequencies:", results)
    print("Probabilities:", {k: v/n for k, v in results.items()})


def main():
    print("=== Random Simulation Application ===")
    print("1. Coin Flip Simulation")
    print("2. Dice Roll Simulation")
    
    choice = int(input("Enter your choice (1 or 2): "))
    n = int(input("Enter number of trials: "))

    if choice == 1:
        coin_flip(n)
    elif choice == 2:
        dice_roll(n)
    else:
        print("Invalid choice! Please enter 1 or 2.")

if __name__ == "__main__":
    main()
