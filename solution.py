"""
Group Anagrams
==============
Implement the function below. Do not rename it or change its signature.
"""


def group_anagrams(strs: list[str]) -> list[list[str]]:
    """
    Group anagrams together.

    Args:
        strs: A list of lowercase strings.

    Returns:
        A list of groups (each group is a sorted list of anagrams).
        Groups are sorted by their first element.
    """
    raise NotImplementedError


if __name__ == "__main__":
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    print(result)
    # Expected: [["ate","eat","tea"],["bat"],["nat","tan"]]
