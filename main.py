"""One-line recipe for the perfect pancakes.

Prints exactly one line: a complete, cookable pancake recipe with
quantities, the two mistakes that ruin pancakes (overmixing and
pressing them flat), and the resting trick that keeps them fluffy.
"""

RECIPE = (
    "Whisk 200g flour, 2 tsp baking powder, 1 tbsp sugar and 1/2 tsp salt, "
    "then stir in 300ml milk, 1 egg and 30g melted butter only until the "
    "lumps look like cottage cheese (a smooth batter is just gluten and "
    "regret), rest it 10 minutes while the pan warms over medium heat, "
    "ladle in 80ml rounds onto a whisper of butter, flip exactly once when "
    "the bubbles pop and stay open like tiny craters, give them 60-90 "
    "seconds more and never press them flat with the spatula as if you are "
    "interrogating them, then stack under a clean tea towel for 2 minutes "
    "so they steam themselves into clouds before the maple syrup flood."
)


def main() -> None:
    print(RECIPE)


if __name__ == "__main__":
    main()