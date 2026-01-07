# -*- coding: utf-8 -*-

from odoo import models

class AccountMove(models.Model):
    _inherit = 'account.move'

    def _get_portal_return_action(self):
        """ Override to ensure portal displays full invoice report """
        self.ensure_one()
        # Call the parent method which returns the portal view action
        return super()._get_portal_return_action()
