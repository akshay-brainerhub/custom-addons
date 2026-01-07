{
    'name': 'Sale Order Custom Fields',
    'version': '1.0',
    'category': 'Sales',
    'summary': 'Restores missing custom fields for Sale Orders',
    'description': """
        Defines custom fields that were present in the database dump but missing from the code.
        This resolves OwlErrors in the web client.
    """,
    'depends': ['sale', 'sale_stock'],
    'data': [
        'views/sale_order_view.xml',
        'views/product_template_view.xml',
    ],
    'installable': True,
    'auto_install': False,
}
