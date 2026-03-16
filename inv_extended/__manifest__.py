# -*- coding: utf-8 -*-
{
    'name': 'Invoicing',
    'version': '18.0.0.0.1',
    'category': 'Accounting/Accounting',
    'sequence': 30,
    'summary': 'Invoices, Payments, Follow-ups & Bank synchronization (Enterprise)',
    'icon': '/account/static/description/icon.png',
    'description': """Accoutnant""",
    'depends': ['account', 'web_tour'],
    'data': [
        'data/ir_cron.xml',
        'data/digest_data.xml',
        'data/account_accountant_tour.xml',

        'security/ir.model.access.csv',
        'security/account_accountant_security.xml',

        'views/account_account_views.xml',
        'views/account_fiscal_year_view.xml',
        'views/account_journal_dashboard_views.xml',
        'views/account_move_views.xml',
        'views/account_payment_views.xml',
        'views/account_reconcile_views.xml',
        'views/account_reconcile_model_views.xml',
        'views/account_accountant_menuitems.xml',
        'views/digest_views.xml',
        'views/res_config_settings_views.xml',
        'views/product_views.xml',
        'views/bank_rec_widget_views.xml',
        'views/report_invoice.xml',
        'wizard/account_change_lock_date.xml',
        'wizard/account_auto_reconcile_wizard.xml',
        'wizard/account_reconcile_wizard.xml',
        'wizard/reconcile_model_wizard.xml',
    ],

    'post_init_hook': '_account_accountant_post_init',
    'uninstall_hook': "uninstall_hook",
    'assets': {
        'web.assets_backend': [
            'inv_extended/static/src/js/tours/account_accountant.js',
            'inv_extended/static/src/components/**/*',
            'inv_extended/static/src/**/*.xml',
        ],
        'web.assets_unit_tests': [
            'inv_extended/static/tests/**/*',
            ('remove', 'inv_extended/static/tests/tours/**/*'),
        ],
        'web.assets_tests': [
            'inv_extended/static/tests/tours/**/*',
        ],
    },
    'demo': [
        'demo/demo_data.xml',
    ]
}
