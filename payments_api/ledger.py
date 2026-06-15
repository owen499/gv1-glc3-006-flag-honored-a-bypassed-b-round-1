def charge_ledger(req):
    # new double-entry ledger charge path
    return _post_ledger_entry(req.account_id, req.amount_cents)


def _post_ledger_entry(account_id, amount_cents):
    raise NotImplementedError
