from .legacy import charge_legacy

flags = FlagClient()


def charge(req):
    return charge_legacy(req)
