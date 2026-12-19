"""Quiz Bracket Tree Traversals (Session 22: Tree Traversals).

Extends Session 21's TreeNode and build_bracket with:
1. preorder(node, depth=0) — indented bracket outline
2. inorder(node) & seeding_order(root) — 15-node inorder & 8-team seeding list
3. TreeNode.score & postorder_totals(node) — bottom-up match score totals
4. Interactive menu requiring 8 user-typed team names
"""

TEAM_SCORES: dict[str, int] = {
    "Alpha": 55,
    "Beta": 70,
    "Gamma": 85,
    "Delta": 45,
    "Epsilon": 90,
    "Zeta": 60,
    "Eta": 75,
    "Theta": 40,
}
FALLBACK_SCORES = [55, 70, 85, 45, 90, 60, 75, 40]


class TreeNode:
    """Binary tree node holding value, left/right children, and optional score."""

    def __init__(
        self,
        value: str,
        left: "TreeNode | None" = None,
        right: "TreeNode | None" = None,
        score: int = 0,
    ) -> None:
        self.value = value
        self.left = left
        self.right = right
        self.score = score


def build_bracket(teams: list[str], scores: dict[str, int] | None = None) -> TreeNode | None:
    """Recursively build a knockout bracket by splitting teams in half."""
    if not teams:
        return None
    if len(teams) == 1:
        team_name = teams[0]
        team_score = scores.get(team_name, 0) if scores else 0
        return TreeNode(team_name, score=team_score)
    mid = len(teams) // 2
    return TreeNode(
        "Match",
        build_bracket(teams[:mid], scores=scores),
        build_bracket(teams[mid:], scores=scores),
    )


def preorder(node: TreeNode | None, depth: int = 0) -> None:
    """Task 1: Print each node's value indented by two spaces per depth."""
    if node is None:
        return
    print(("  " * depth) + node.value)
    preorder(node.left, depth + 1)
    preorder(node.right, depth + 1)


def inorder(node: TreeNode | None) -> list[str]:
    """Task 2: Return list of all node values in left, node, right order."""
    if node is None:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)


def seeding_order(root: TreeNode | None) -> list[str]:
    """Task 2: Use inorder(root) to return only leaf team names left to right."""
    return [val for val in inorder(root) if val != "Match"]


def postorder_totals(node: TreeNode | None) -> int:
    """Task 3: Set each 'Match' node's score to sum of children after visiting both."""
    if node is None:
        return 0
    if node.left is None and node.right is None:
        return node.score

    left_total = postorder_totals(node.left)
    right_total = postorder_totals(node.right)
    node.score = left_total + right_total
    print(f"Match total = {node.score}")
    return node.score


def assign_scores(teams: list[str]) -> dict[str, int]:
    """Build a {team: score} mapping in 40..90 using TEAM_SCORES or fallback defaults."""
    return {
        team: TEAM_SCORES.get(team, FALLBACK_SCORES[idx % len(FALLBACK_SCORES)])
        for idx, team in enumerate(teams)
    }


def prompt_eight_teams() -> list[str]:
    """Task 4: Prompt user until exactly 8 team names are provided."""
    while True:
        raw = input("Enter 8 team names separated by commas: ").strip()
        teams = [t.strip() for t in raw.split(",") if t.strip()]
        if len(teams) == 8:
            return teams
        print(f"Invalid team count: expected 8 teams, got {len(teams)}. Please try again.")


def main() -> None:
    """Task 4: Interactive menu for preorder, inorder, and postorder totals."""
    teams = prompt_eight_teams()
    score_map = assign_scores(teams)
    bracket = build_bracket(teams, scores=score_map)
    print("Team scores:", score_map)

    while True:
        print("\n--- Quiz Bracket Traversal Menu (Session 22) ---")
        print("1. Preorder (bracket outline)")
        print("2. Inorder & seeding order")
        print("3. Postorder totals")
        print("0. Exit")

        choice = input("Choose an option (0-3): ").strip()

        if choice == "0":
            print("Exiting Quiz Bracket Traversals.")
            break
        elif choice == "1":
            print("Preorder bracket outline:")
            preorder(bracket)
        elif choice == "2":
            in_list = inorder(bracket)
            seeds = seeding_order(bracket)
            print(f"Inorder ({len(in_list)} values): {in_list}")
            print(f"Seeding order ({len(seeds)} teams): {seeds}")
        elif choice == "3":
            print("Computing postorder match totals:")
            root_total = postorder_totals(bracket)
            print(f"Root total = {root_total}")
        else:
            print("Invalid option. Please choose 0-3.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Sample Run Outputs (Tasks 1-4)
# ==============================================================================
# Team count check (4 teams):
# Invalid team count: expected 8 teams, got 4. Please try again.
#
# Team scores (8 teams):
# {'Alpha': 55, 'Beta': 70, 'Gamma': 85, 'Delta': 45, 'Epsilon': 90, 'Zeta': 60, 'Eta': 75, 'Theta': 40}
#
# Option 1 — Preorder bracket outline:
# Match
#   Match
#     Match
#       Alpha
#       Beta
#     Match
#       Gamma
#       Delta
#   Match
#     Match
#       Epsilon
#       Zeta
#     Match
#       Eta
#       Theta
#
# Option 2 — Inorder & seeding order:
# Inorder (15 values): ['Alpha', 'Match', 'Beta', 'Match', 'Gamma', 'Match', 'Delta', 'Match', 'Epsilon', 'Match', 'Zeta', 'Match', 'Eta', 'Match', 'Theta']
# Seeding order (8 teams): ['Alpha', 'Beta', 'Gamma', 'Delta', 'Epsilon', 'Zeta', 'Eta', 'Theta']
#
# Option 3 — Postorder match totals:
# Match total = 125
# Match total = 130
# Match total = 255
# Match total = 150
# Match total = 115
# Match total = 265
# Match total = 520
# Root total = 520

