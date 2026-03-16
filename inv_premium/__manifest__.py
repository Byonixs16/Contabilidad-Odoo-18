{
    'name': 'Accounting',
    'version': '18.0.0.0.1',
    'category': 'Accounting/Accounting',
    'summary': 'Manage financial and analytic accounting',
    'description': """Accoutant""",
    'depends': ['inv_extended'],
    'data': [
        'data/account_accountant_data.xml',
        'security/accounting_security.xml',
        'views/res_config_settings.xml',
        'views/partner_views.xml',
    ],
    'demo': ['demo/account_accountant_demo.xml'],
    'post_init_hook': '_accounting_post_init',
    'uninstall_hook': "uninstall_hook",
    'assets': {
        'web.assets_backend': [
            'accountant/static/src/js/tours/accountant.js',
        ],
        'web.assets_tests': [
            'accountant/static/tests/tours/*',
        ],
    }
}
