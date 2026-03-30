# Python Coding Assessment

## Problem: Group Anagrams

Given a list of strings, group the anagrams together. An anagram is a word formed by rearranging the letters of another word. Return a list of groups, where each group is a sorted list of anagrams. The groups themselves should be sorted by their first element.

### Function Signature

```python
def group_anagrams(strs: list[str]) -> list[list[str]]:
```

### Examples

| Input | Output |
|---|---|
| `["eat","tea","tan","ate","nat","bat"]` | `[["ate","eat","tea"],["bat"],["nat","tan"]]` |
| `[""]` | `[[""]]` |
| `["a"]` | `[["a"]]` |

### Constraints

- `0 <= len(strs) <= 10,000`
- `0 <= len(strs[i]) <= 100`
- `strs[i]` consists of lowercase English letters only

### What We Evaluate

- Correctness across edge cases
- Time/space complexity
- Code clarity and style

---

## How to Submit

1. **Fork** this repository
2. Implement your solution in `solution.py` — do not rename the function or file
3. Open a **Pull Request** back to `main`
4. GitHub Actions will run automatically — green check = all tests pass
5. Use only the Python standard library (no external packages)
