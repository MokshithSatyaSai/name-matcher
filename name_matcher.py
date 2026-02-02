from difflib import SequenceMatcher

# --- Data Preparation: at least 30 similar-ish names ---
NAMES = [
    "Geetha", "Geeta", "Gita", "Githa", "Geetika",
    "Geetanjali", "Gita Devi", "Geet", "Geetu", "Gittu",
    "Gitu", "Geethamma", "Geethalaxmi", "Geetanjalee", "Geethika",
    "Geethal", "Geethan", "Geethanand", "Geethanjali", "Geetharani",
    "Geethasri", "Geetanjalee", "Geetanshi", "Geetanshu", "Geety",
    "Geetali", "Geetashri", "Geets", "Geetinder", "Geetanj",
    "Githu", "Githika", "Geethesh", "Geetesh"
]

def similarity(a: str, b: str) -> float:
    """Compute similarity score between two names in [0, 1]."""
    return SequenceMatcher(None, a.lower().strip(), b.lower().strip()).ratio()

def get_matching_names(input_name: str, top_n: int = 10):
    """
    Returns:
      best_match: (name, score)
      ranked_matches: list[(name, score)] sorted by score desc
    """
    scores = []
    for name in NAMES:
        score = similarity(input_name, name)
        scores.append((name, score))

    # Sort by score (descending), then by name to keep it stable
    scores.sort(key=lambda x: (-x[1], x[0]))

    best_match = scores[0]
    ranked_matches = scores[:top_n]
    return best_match, ranked_matches

if __name__ == "__main__":
    user_input = input("Enter a name: ").strip()
    best_match, ranked = get_matching_names(user_input, top_n=10)

    print("\nBest Match:")
    print(f"  {best_match[0]} (score: {best_match[1]:.4f})")

    print("\nList of Matches (ranked):")
    for name, score in ranked:
        print(f"  {name:15s}  score: {score:.4f}")