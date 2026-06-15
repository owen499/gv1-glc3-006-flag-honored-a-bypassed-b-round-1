from .flags import FlagClient
from .legacy import charge_legacy
from .ledger import charge_ledger

flags = FlagClient()


def charge(req):
    if flags.enabled("ledger_charge_path", req.account_id):
        return charge_ledger(req)
    return charge_legacy(req)
