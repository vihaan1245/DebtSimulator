from Debt_Simulator import settings

def Currency(request): 
    code = request.session.get("currency_code", getattr(settings, "default_currency_code", "INR"))
    currency = dict(getattr(settings, "Currency_options", [("INR", "₹")]))
    symbol = currency[code]
    return {"code": code, "symbol" : symbol, "Currency_options" : getattr(settings, "Currency_options")} 