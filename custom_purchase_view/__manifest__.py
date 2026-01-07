{
    'name': 'Custom Purchase View',
    'version': '17.0.1.0.0',
    'category': 'Purchase',
    'summary': 'Adds custom fields to Purchase Order view',
    'description': """
        This module adds the following fields to the Purchase Order form:
        - Date Planned MPS (date_planned_mps)
        - Packaging (product_packaging_id) in order lines
        - Packaging Quantity (product_packaging_qty) in order lines
    """,
    'depends': ['purchase', 'stock', 'purchase_stock'],
    'data': [
        'views/purchase_order_view.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
