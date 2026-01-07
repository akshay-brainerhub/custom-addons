{
    'name': 'Custom CRM View',
    'version': '1.0',
    'category': 'Sales/CRM',
    'summary': 'Add custom filters to CRM Lead search view',
    'description': """
        This module adds the following custom fields to the CRM Lead search view:
        - Ingressi
        - Intervento
        - Seguito
        - Arch.
        - Tipo Intervento
    """,
    'depends': ['crm'],
    'data': [
        'views/crm_lead_view.xml',
    ],
    'installable': True,
    'application': False,
}
