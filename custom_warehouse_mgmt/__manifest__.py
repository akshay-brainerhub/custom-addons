{
    'name': 'Custom Warehouse Management',
    'version': '1.0',
    'category': 'Inventory',
    'summary': 'Full Custom Warehouse Integration (Modula & Ciampalini)',
    'description': """
        replicates Enterprise Studio customizations for custom warehouse tables.
    """,
    'depends': ['stock', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/warehouse_mgmt_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
