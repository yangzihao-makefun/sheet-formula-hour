# Entry for "One Spreadsheet Formula That Saves an Hour":
# writes the formula guide (under the 1000-character cap) to entry.txt.
import os

TEXT = """The one-formula list cleaner (Google Sheets)

Paste in B2; it spills a clean, sorted, de-duplicated list:

=SORT(UNIQUE(FILTER(A2:A,A2:A<>"")))

Example: A is a messy sign-up list, B is what spills out.

A (input)     B (result)
zoe@x.com     amy@x.com
amy@x.com     mia@x.com
(blank)       zoe@x.com
zoe@x.com
mia@x.com
amy@x.com

When to use it: whenever you would copy a column, delete blanks,
run Remove Duplicates and sort by hand -- mailing lists, attendee
names, SKUs. One cell does all four steps and updates itself as
new rows land in A.

Error checklist:
- #REF! = something blocks the spill; clear column B below B2.
- "amy@x.com " (trailing space) counts as a different entry. For
  dirty imports use FILTER(TRIM(A2:A),TRIM(A2:A)<>"") inside.
- Numbers stored as text sort apart from real numbers and fake
  duplicates; format the column as numbers first.
- Start at A2, not A1, or the header "Email" joins your list.
- Some Excel locales want semicolons between arguments instead.
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
