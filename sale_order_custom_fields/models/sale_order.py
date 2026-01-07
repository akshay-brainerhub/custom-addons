from odoo import models, fields

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    total_cost_of_lines = fields.Float(string="Total Cost Of Lines")
    total_recharge = fields.Float(string="Total Recharge")
    x_studio_costo_ok = fields.Boolean(string="Costo OK")
    x_studio_costo_ok_1 = fields.Boolean(string="Costo OK 1")
    
    # Other fields that might be missing
    subscription_state = fields.Char(string="Subscription State")
    recurring_monthly = fields.Float(string="Recurring Monthly")
    recurring_total = fields.Monetary(string="Recurring Total", currency_field='currency_id')
    amount_to_invoice = fields.Monetary(string="Amount to invoice", currency_field='currency_id')
    plan_id = fields.Many2one('sale.subscription.plan', string="Recurring Plan")
    
    x_studio_imax_nautica = fields.Boolean(string="IMax Nautica")
    x_studio_imax_api = fields.Char(string="IMax API")
    x_studio_pagato_ok = fields.Boolean(string="PAGATO OK")
    x_studio_notes = fields.Html(string="Notes")

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    x_studio_costo = fields.Float(string="Costo")
    x_studio_imax = fields.Boolean(
        string="Imax",
        related='product_id.product_tmpl_id.x_studio_imax',
        readonly=True,
        store=False
    )


class SaleSubscriptionPlan(models.Model):
    _name = 'sale.subscription.plan'
    _description = 'Subscription Plan'
    
    name = fields.Char(string="Name")
