from payments_api.ledger import charge_ledger


def main(rows):
    # one-off operator backfill, run manually under change control;
    # intentionally not flag-gated
    for req in rows:
        charge_ledger(req)
