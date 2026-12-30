# Data problems and decisions

| Table.column | Problem | Rows | Decision | Reason | Alternative |
|---|---|---|---|---|---|
| bronze_members.join_date | Mixed date formats: DD/MM/YYYY and YYYY-MM-DD |  |  |  |  |			
| bronze_members.postcode | Inconsistent letter case, e.g. zz5 9wz and ZZ9 7ZL |  |  |  |  |
| bronze_loans_2025_h1, bronze_loans_2025_h2 | Inconsistent column order: loan_date and return_date are in different positions | 3,186 (H2) |  |  |  |
| bronze_loans_2025_h1.loan_date | Mixed date formats |  |  |  |  |
| bronze_loans_2025_h1.due_date | Mixed date formats |  |  |  |  |
| bronze_loans_2025_h1.return_date | Mixed date formats |  |  |  |  |
| bronze_loans_2025_h2.loan_date | Mixed date formats |  |  |  |  |
| bronze_loans_2025_h2.due_date | Mixed date formats |  |  |  |  |
| bronze_loans_2025_h2.return_date | Mixed date formats |  |  |  |  |