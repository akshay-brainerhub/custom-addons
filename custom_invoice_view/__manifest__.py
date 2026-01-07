{
    'name': 'Custom Invoice View',
    'version': '17.0.1.0.0',
    'category': 'Accounting',
    'summary': 'Adds payment date to invoice form view',
    'description': """
        This module adds a 'Pagato il' (Paid on) field to the invoice form view
        when the invoice is in 'Paid' or 'In Payment' state.
    """,
    'depends': ['account'],
    'data': [
        'views/account_move_view.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
