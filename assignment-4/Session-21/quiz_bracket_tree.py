"""Quiz Bracket Tree (Session 21: Tree Fundamentals).

Implements a binary tree for a knockout quiz tournament:
1. TreeNode(value, left=None, right=None) and hand-built 7-node bracket
2. Recursive count_nodes(node) and count_leaves(node) (no loops)
3. Recursive height(node) and depth_of(node, target)
4. Recursive build_bracket(teams) for 8 teams (15 nodes, 8 leaves, height 3)
"""


class TreeNode:
    """Binary tree node holding value, left child, and right child."""

    def __init__(
        self,
        value: str,
        left: "TreeNode | None" = None,
        right: "TreeNode | None" = None,
    ) -> None:
        self.value = value
        self.left = left
        self.right = right


def count_nodes(node: TreeNode | None) -> int:
    """Task 2: Recursively count all nodes in the tree (no loops)."""
    if node is None:
        return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)


def count_leaves(node: TreeNode | None) -> int:
    """Task 2: Recursively count leaf nodes in the tree (no loops)."""
    if node is None:
        return 0
    if node.left is None and node.right is None:
        return 1
    return count_leaves(node.left) + count_leaves(node.right)


def height(node: TreeNode | None) -> int:
    """Task 3: Return tree height where a single leaf has height 0 (None -> -1)."""
    if node is None:
        return -1
    left_h = height(node.left)
    right_h = height(node.right)
    return 1 + (left_h if left_h >= right_h else right_h)


def depth_of(node: TreeNode | None, target: str, depth: int = 0) -> int:
    """Task 3: Return steps below root to target value, or -1 if absent."""
    if node is None:
        return -1
    if node.value == target:
        return depth
    left_depth = depth_of(node.left, target, depth + 1)
    if left_depth != -1:
        return left_depth
    return depth_of(node.right, target, depth + 1)


def build_bracket(teams: list[str]) -> TreeNode | None:
    """Task 4: Recursively build a knockout bracket by splitting teams in half."""
    if not teams:
        return None
    if len(teams) == 1:
        return TreeNode(teams[0])
    mid = len(teams) // 2
    return TreeNode("Match", build_bracket(teams[:mid]), build_bracket(teams[mid:]))


def main() -> None:
    """Run all Session 21 binary tree tasks and print results."""
    # --- Task 1: Hand-build 7-node quiz knockout bracket ---
    semi_1 = TreeNode("Semi 1", TreeNode("Team Alpha"), TreeNode("Team Beta"))
    semi_2 = TreeNode("Semi 2", TreeNode("Team Gamma"), TreeNode("Team Delta"))
    final = TreeNode("Final", semi_1, semi_2)

    print("Task 1 — 7-Node Bracket Inspection")
    print("Root value         :", final.value)
    print("Left child value   :", final.left.value)
    print("Left-most team     :", final.left.left.value)

    # --- Task 2: count_nodes & count_leaves ---
    print("\nTask 2 — Recursive Counts")
    print(f"7-node bracket -> nodes: {count_nodes(final)}, leaves: {count_leaves(final)}")
    print(f"None tree      -> nodes: {count_nodes(None)}, leaves: {count_leaves(None)}")

    # --- Task 3: height & depth_of ---
    print("\nTask 3 — Height & Depth")
    print("Tree height            :", height(final))
    print("depth_of('Final')      :", depth_of(final, "Final"))
    print("depth_of('Semi 2')     :", depth_of(final, "Semi 2"))
    print("depth_of('Team Gamma') :", depth_of(final, "Team Gamma"))
    print("depth_of('Team Omega') :", depth_of(final, "Team Omega"))

    # --- Task 4: build_bracket with 8 teams ---
    eight_teams = [
        "Team Alpha", "Team Beta", "Team Gamma", "Team Delta",
        "Team Epsilon", "Team Zeta", "Team Eta", "Team Theta",
    ]
    bracket_8 = build_bracket(eight_teams)
    print("\nTask 4 — Recursive 8-Team Bracket")
    print("Root value :", bracket_8.value)
    print("Nodes      :", count_nodes(bracket_8))
    print("Leaves     :", count_leaves(bracket_8))
    print("Height     :", height(bracket_8))


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Output (python quiz_bracket_tree.py)
# ==============================================================================
# Task 1 — 7-Node Bracket Inspection
# Root value         : Final
# Left child value   : Semi 1
# Left-most team     : Team Alpha
#
# Task 2 — Recursive Counts
# 7-node bracket -> nodes: 7, leaves: 4
# None tree      -> nodes: 0, leaves: 0
#
# Task 3 — Height & Depth
# Tree height            : 2
# depth_of('Final')      : 0
# depth_of('Semi 2')     : 1
# depth_of('Team Gamma') : 2
# depth_of('Team Omega') : -1
#
# Task 4 — Recursive 8-Team Bracket
# Root value : Match
# Nodes      : 15
# Leaves     : 8
# Height     : 3

