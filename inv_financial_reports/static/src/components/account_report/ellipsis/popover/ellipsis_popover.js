/** @odoo-module */

import { Component } from "@odoo/owl";

export class AccountReportEllipsisPopover extends Component {
    static template = "inv_financial_reports.AccountReportEllipsisPopover";
    static props = {
        close: Function,
        name: String,
        copyEllipsisText: Function,
    };
}
