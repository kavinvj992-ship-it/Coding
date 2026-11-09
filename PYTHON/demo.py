def repeatedSubstringPattern(s: str) -> bool:
    # Double the string and remove the first and last characters
    doubled = (s + s)[1:-1]
    # Check if original string s exists in the modified doubled string
    return s in doubled

# Example usage:
print(repeatedSubstringPattern("abcabcabc"))  # True
print(repeatedSubstringPattern("xyzxyzxy"))   # False
print(repeatedSubstringPattern("abab"))       # True