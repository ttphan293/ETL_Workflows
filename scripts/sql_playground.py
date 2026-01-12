"""
1. All source tables are loaded as Pandas DataFrames.
2. Results are limited to 200 rows.
3. The final line of your code should be a Pandas DataFrame object;
    other data types or statements may not work properly.

Sample Python Coding Question
Q25: Shortest film (easy)
https://sqlpad.io/questions/25/shortest-film/

Instruction

Write a query to return the title of the film with the minimum duration.
A movie's duration can be found using the length column.
If there are ties, e.g., two movies have the same length, return either one of them.

Tables: film
 
"""

import pandas as pd

film.head(10)
# Find the film title with the minimum duration (length).
# If there are ties, idxmin will return the first one — which satisfies "return either one of them".
# The final expression must be a Pandas DataFrame object, so we return a single-row DataFrame.
result = film.loc[[film['length'].idxmin()], ['title']]

return result