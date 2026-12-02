Prints the billed time entries on the customer invoice itself, on a page of
their own after the totals, instead of only the summed line ("7.50 hours of
development"):

- grouped by task, with the date, the description and the time spent, a
  subtotal per task and the total;
- within each task the oldest time entry first, or the newest first, as
  set for the company;
- without a column for the employee;
- time entries without a task under "Other services".

Three levels decide whether they are printed, each one overriding the one
above: the customer, the invoice and the invoice line that billed them.

The e-mail of the invoice carries no second time sheet: the report
*Timesheets* that Odoo 20 attaches to it is left out.
