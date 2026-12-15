import fs from "node:fs";

// Spreadsheet-formula bounty entry: writes the guide to entry.txt.

const guide = `A pivot table from one cell (Google Sheets)

Put this in E2; a ranked sales summary appears:

=QUERY(A2:C,"select A,sum(C) group by A order by sum(C) desc label sum(C) 'Total'",0)

Example: A:C raw log, E:F what QUERY returns.

Region  Rep   Amount     Region  Total
North   Ana   120        South   410
South   Ben   260        North   300
North   Ana   180        East    95
East    Cy    95
South   Ben   150

Use it when month-end means grouping hundreds of rows by
hand. Append new log rows and totals re-rank themselves;
no pivot editor, no refresh button, no stale copy.

Traps:
- Text in Amount ("120" as a string) makes sum(C) return
  nothing for that group; convert the column to numbers.
- A blank Region creates an empty group at the bottom;
  add "where A is not null" before "group by".
- The header row must stay out: A2:C, not A1:C, or the
  word Amount poisons the sum.
- Column letters in the query string are case-sensitive
  in some locales; keep them capitalised as shown.
`;

const dir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
fs.mkdirSync(dir, { recursive: true });
fs.writeFileSync(dir + "/entry.txt", guide);
console.log(guide.length);
