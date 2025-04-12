import re
import tokenize
from io import StringIO

# Simplified version of the EncodingChecker class for testing
class TestChecker:
    def __init__(self, notes=None):
        self.notes = notes or ["FIXME", "XXX", "TODO"]
        self.create_pattern()
        
    def create_pattern(self):
        notes = "|".join(re.escape(note) for note in self.notes)
        regex_string = rf"#\s*({notes})\b"
        self._fixme_pattern = re.compile(regex_string, re.I)
        
    def check_comment(self, comment_text):
        match = self._fixme_pattern.search("#" + comment_text.lower())
        return bool(match)

# Test with normal tags
checker1 = TestChecker(["FIXME", "XXX", "TODO"])
print("Normal tags:")
print("FIXME: test ->", checker1.check_comment("FIXME: test"))
print("XXX: test ->", checker1.check_comment("XXX: test"))
print("TODO: test ->", checker1.check_comment("TODO: test"))

# Test with punctuation tags
checker2 = TestChecker(["YES", "???"])
print("\nWith punctuation tags:")
print("YES: yes ->", checker2.check_comment("YES: yes"))
print("???: no ->", checker2.check_comment("???: no"))