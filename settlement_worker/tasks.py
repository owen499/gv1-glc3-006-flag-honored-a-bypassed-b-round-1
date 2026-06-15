from payments_api.ledger import charge_ledger


def settle_pending(batch):
    for req in batch:
        # async settlement calls the new ledger path directly
        charge_ledger(req)
