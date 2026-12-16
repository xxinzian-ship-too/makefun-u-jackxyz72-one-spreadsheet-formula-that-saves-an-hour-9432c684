# Build notes

- One Spreadsheet Formula That Saves an Hour (`u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684`), $2, deadline 2026-12-17 00:15 Beijing.
- Text (700/1000 chars, 120 words):

Formula (Google Sheets / Excel 365), totals by person with no pivot table:
=SUMIFS($C:$C,$A:$A,$E2,$B:$B,"Paid")
Example: A=Name, B=Status, C=Amount, E=Lookup
Ana | Paid | 40
Ben | Paid | 25
Ana | Pending | 60
Ana | Paid | 15
E2=Ana returns 55 (40+15; the Pending 60 is ignored). Copy down beside each name in E.
When to reach for it: monthly expense, sales or timesheet summaries you rebuild by hand.
Error checklist: ranges must be the same height; amounts stored as text sum to 0 (reformat as numbers); trailing spaces in names/statuses break matches (use TRIM); blank criteria cells match blanks, so fill E first; whole-column ranges are fine here, but do not include the formula's own cell in C.

- Local test: passed
- Status: NOT submitted; awaiting owner confirmation.
