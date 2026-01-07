from odoo import models, fields, api
import math

class XCiampalini(models.Model):
    _name = 'x_ciampalini'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Ciampalini Warehouse Tracking'
    _rec_name = 'x_studio_id'

    x_studio_id = fields.Char(string='ID', tracking=True)
    x_name = fields.Char(string='Name')
    x_studio_descrizione = fields.Text(string='Descrizione')
    x_studio_misure = fields.Char(string='Misure')
    x_studio_sub1_stato = fields.Char(string='Stato', tracking=True)
    x_studio_giacenza = fields.Float(string='Giacenza', tracking=True)
    x_studio_umi = fields.Char(string='UMI')
    x_studio_disponibilita = fields.Char(string='Disponibilita')
    x_studio_sottoscorta = fields.Char(string='Sottoscorta')
    x_studio_magazzino = fields.Char(string='Magazzino')
    x_studio_udc = fields.Char(string='UDC')
    x_studio_scomparto = fields.Char(string='Scomparto')
    x_studio_euro_singolo = fields.Char(string='€/singolo')
    x_studio_euro_tot = fields.Char(string='€/tot')
    x_studio_info = fields.Text(string='Info')
    x_sottoscorta_float = fields.Float(string='Sottoscorta (Float)', compute='_compute_sottoscorta_float', store=True)
    x_is_below_sottoscorta = fields.Boolean(string='Below Sottoscorta', compute='_compute_sottoscorta_float', store=True)
    x_is_at_sottoscorta = fields.Boolean(string='At Sottoscorta', compute='_compute_sottoscorta_float', store=True)
    x_highlight_red = fields.Boolean(string='Highlight Red', compute='_compute_highlight_flags', store=True)
    x_highlight_yellow = fields.Boolean(string='Highlight Yellow', compute='_compute_highlight_flags', store=True)

    # Fields from Enterprise Image
    x_studio_hidden_sorting_priority = fields.Integer(string='Sorting Priority', compute='_compute_sorting_priority', store=True)
    x_studio_hidden_giacenzavalue_for_sorting = fields.Float(string='Hidden Giacenza', related='x_studio_giacenza', store=False)
    x_studio_pre = fields.Char(string='Pre')
    x_studio_ubicazione = fields.Text(string='Ubicazione')
    x_studio_valoresingolo = fields.Char(string='Valore Singolo', related='x_studio_euro_singolo', store=False)
    x_studio_valoretotale = fields.Char(string='Valore Totale', related='x_studio_euro_tot', store=False)
    x_studio_additionalinfo = fields.Text(string='Additional Info', related='x_studio_info', store=False)

    @api.depends('x_studio_disponibilita')
    def _compute_sorting_priority(self):
        for record in self:
            disp = record.x_studio_disponibilita or ''
            if '🔴' in disp:
                record.x_studio_hidden_sorting_priority = 1
            elif '🟡' in disp or '🟠' in disp:
                record.x_studio_hidden_sorting_priority = 2
            else:
                record.x_studio_hidden_sorting_priority = 3

    @api.depends('x_studio_disponibilita')
    def _compute_highlight_flags(self):
        for record in self:
            disp = record.x_studio_disponibilita or ''
            record.x_highlight_red = '🔴' in disp
            record.x_highlight_yellow = '🟡' in disp or '🟠' in disp

    @api.depends('x_studio_sottoscorta', 'x_studio_giacenza')
    def _compute_sottoscorta_float(self):
        for record in self:
            try:
                val = record.x_studio_sottoscorta.replace(',', '.') if record.x_studio_sottoscorta else '0'
                sottoscorta = float(val)
                record.x_sottoscorta_float = sottoscorta
                
                giacenza = record.x_studio_giacenza
                
                # Yellow: Approximately equal
                if math.isclose(giacenza, sottoscorta, abs_tol=0.01):
                    record.x_is_at_sottoscorta = True
                    record.x_is_below_sottoscorta = False
                # Red: Strictly less than AND not equal
                elif giacenza < sottoscorta:
                    record.x_is_at_sottoscorta = False
                    record.x_is_below_sottoscorta = True
                else:
                    record.x_is_at_sottoscorta = False
                    record.x_is_below_sottoscorta = False
                    
            except ValueError:
                record.x_sottoscorta_float = 0.0
                record.x_is_below_sottoscorta = False
                record.x_is_at_sottoscorta = False

    def action_view_routes(self):
        return True

class XModula(models.Model):
    _name = 'x_modula'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Modula Warehouse Tracking'
    _rec_name = 'x_studio_id'

    x_studio_id = fields.Char(string='ID', tracking=True)
    x_name = fields.Char(string='Name')
    x_studio_descrizione = fields.Text(string='Descrizione')
    x_studio_misure = fields.Char(string='Misure') # Added
    x_studio_sub1_stato = fields.Char(string='Stato', tracking=True) # Added
    x_studio_giacenza = fields.Float(string='Giacenza', tracking=True)
    x_studio_umi = fields.Char(string='UMI') # Added
    x_studio_disponibilita = fields.Char(string='Disponibilita') # Added
    x_studio_sottoscorta = fields.Char(string='Sottoscorta') # Added
    x_studio_magazzino = fields.Char(string='Magazzino')
    x_studio_udc = fields.Char(string='UDC') # Added
    x_studio_scomparto = fields.Char(string='Scomparto') # Added
    x_studio_euro_singolo = fields.Char(string='€/singolo') # Added
    x_studio_euro_tot = fields.Char(string='€/tot')
    x_studio_info = fields.Text(string='Info') # Added
    x_sottoscorta_float = fields.Float(string='Sottoscorta (Float)', compute='_compute_sottoscorta_float', store=True)
    x_is_below_sottoscorta = fields.Boolean(string='Below Sottoscorta', compute='_compute_sottoscorta_float', store=True)
    x_is_at_sottoscorta = fields.Boolean(string='At Sottoscorta', compute='_compute_sottoscorta_float', store=True)
    x_highlight_red = fields.Boolean(string='Highlight Red', compute='_compute_highlight_flags', store=True)
    x_highlight_yellow = fields.Boolean(string='Highlight Yellow', compute='_compute_highlight_flags', store=True)

    # Fields from Enterprise Image
    x_studio_hidden_sorting_priority = fields.Integer(string='Sorting Priority', compute='_compute_sorting_priority', store=True)
    x_studio_hidden_giacenzavalue_for_sorting = fields.Float(string='Hidden Giacenza', related='x_studio_giacenza', store=False)
    x_studio_pre = fields.Char(string='Pre')
    # x_studio_ubicazione already exists below
    x_studio_valoresingolo = fields.Char(string='Valore Singolo', related='x_studio_euro_singolo', store=False)
    x_studio_valoretotale = fields.Char(string='Valore Totale', related='x_studio_euro_tot', store=False)
    x_studio_additionalinfo = fields.Text(string='Additional Info', related='x_studio_info', store=False)

    @api.depends('x_studio_disponibilita')
    def _compute_sorting_priority(self):
        for record in self:
            disp = record.x_studio_disponibilita or ''
            if '🔴' in disp:
                record.x_studio_hidden_sorting_priority = 1
            elif '🟡' in disp or '🟠' in disp:
                record.x_studio_hidden_sorting_priority = 2
            else:
                record.x_studio_hidden_sorting_priority = 3

    @api.depends('x_studio_disponibilita')
    def _compute_highlight_flags(self):
        for record in self:
            disp = record.x_studio_disponibilita or ''
            record.x_highlight_red = '🔴' in disp
            record.x_highlight_yellow = '🟡' in disp or '🟠' in disp

    @api.depends('x_studio_sottoscorta', 'x_studio_giacenza')
    def _compute_sottoscorta_float(self):
        for record in self:
            try:
                val = record.x_studio_sottoscorta.replace(',', '.') if record.x_studio_sottoscorta else '0'
                sottoscorta = float(val)
                record.x_sottoscorta_float = sottoscorta
                
                giacenza = record.x_studio_giacenza
                
                if math.isclose(giacenza, sottoscorta, abs_tol=0.01):
                    record.x_is_at_sottoscorta = True
                    record.x_is_below_sottoscorta = False
                elif giacenza < sottoscorta:
                    record.x_is_at_sottoscorta = False
                    record.x_is_below_sottoscorta = True
                else:
                    record.x_is_at_sottoscorta = False
                    record.x_is_below_sottoscorta = False
                    
            except ValueError:
                record.x_sottoscorta_float = 0.0
                record.x_is_below_sottoscorta = False
                record.x_is_at_sottoscorta = False
    x_studio_ubicazione = fields.Text(string='Ubicazione')

    def action_view_routes(self):
        return True

class XLocation(models.Model):
    _name = 'x_location'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Warehouse Location'
    _rec_name = 'x_complete_name'
    _parent_name = "x_parent_id"

    x_name = fields.Char(string='Location Name', required=True)
    x_complete_name = fields.Char(string='Full Name', compute='_compute_complete_name', store=True, recursive=True)
    x_parent_id = fields.Many2one('x_location', string='Parent')
    x_location_type = fields.Selection([('internal', 'Internal'), ('view', 'View')], default='internal')
    x_company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)

    @api.depends('x_name', 'x_parent_id.x_complete_name')
    def _compute_complete_name(self):
        for loc in self:
            loc.x_complete_name = f"{loc.x_parent_id.x_complete_name}/{loc.x_name}" if loc.x_parent_id else loc.x_name
