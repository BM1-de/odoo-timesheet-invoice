# Copyright 2026 Baumgärtner Marketing GmbH
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    timesheet_invoice_order = fields.Selection(
        [("asc", "Oldest First"), ("desc", "Newest First")],
        string="Order of the Timesheets",
        default="asc",
        required=True,
        help="Order of the time entries printed on invoices, within each task.",
    )
