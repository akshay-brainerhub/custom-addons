from odoo import models, fields, api, _

class AccountMove(models.Model):
    _inherit = 'account.move'

    x_payment_date_display = fields.Html(
        string='Payment Date Display',
        compute='_compute_payment_date_display',
        store=False
    )

    @api.depends('payment_state', 'invoice_payments_widget', 'invoice_date', 'amount_total', 'currency_id')
    def _compute_payment_date_display(self):
        for move in self:
            move.x_payment_date_display = False
            if move.payment_state in ('paid', 'in_payment') and move.move_type == 'out_invoice':
                # Try to get the latest payment date
                dates = []
                
                # Method 1: Check reconciled payments directly if available
                if hasattr(move, '_get_reconciled_payments'):
                    payments = move._get_reconciled_payments()
                    if payments:
                        dates.extend([p.date for p in payments])
                
                # Method 2: Check partials (older Odoo versions or specific contexts)
                if not dates and hasattr(move, '_get_reconciled_invoices_partials'):
                    try:
                        partials = move._get_reconciled_invoices_partials()
                        if isinstance(partials, list):
                            for item in partials:
                                if len(item) == 3:
                                    partial, amount, counterpart_line = item
                                    if counterpart_line.date:
                                        dates.append(counterpart_line.date)
                    except Exception:
                        pass

                # Method 3: Fallback to invoice_date if no payments found but is paid
                if not dates and move.invoice_date:
                    dates.append(move.invoice_date)

                if dates:
                    latest_date = max(dates)
                    formatted_date = latest_date.strftime('%d/%m/%Y')
                    
                    # Format amount
                    amount_str = ""
                    if move.currency_id:
                        amount_str = move.currency_id.format(move.amount_total)
                    else:
                        amount_str = f"{move.amount_total:.2f}"

                    # Create HTML badge
                    # Style mimics the standard payment line: simple text with icon, no background/border
                    # Using text-end to align right if possible, or just simple content
                    html_content = f"""
                        <div style="text-align: right; font-size: 13px;">
                            <i class="fa fa-info-circle" style="color: #008784; margin-right: 5px;" title="Payment Information"></i>
                            Pagato il {formatted_date} <strong>{amount_str}</strong>
                        </div>
                    """
                    move.x_payment_date_display = html_content
