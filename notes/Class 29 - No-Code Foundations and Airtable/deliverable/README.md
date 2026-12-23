# A small database for car loans

Five tables that belong together: customers, dealers, loan files, documents and notes. All the data is invented. Every link was tested, and a wrong customer ID is refused.

## To put it into Airtable (about 10 minutes)

1. Airtable → Create → Build an app on your own → name it "Car loans practice".
2. Add or import → CSV file. Bring in the five files, one by one.
3. In `loan_files`, change `customer_id` to "Link to another record → customers", and `dealer_id` to dealers.
4. In `documents` and `notes`, change `file_id` to a link to loan_files.
5. Check these answers:

| Question | Right answer |
|---|---|
| Open files for Sunrise Motors | 2 of 3 |
| Files with a missing paper | F02 (salary slip), F05 (PAN) |
| Files for customer C01 | F01 and F07 |
| Loan as a share of the car's price, F02 | 90% |
| Days from open to close, F03 | 4 |

*Made with Claude's help, December 2026.*
