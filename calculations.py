"""Authoritative fee rules. Only 'Stand Alone DG Set' uses DG fees."""
INDUSTRIES = ["Industry", "Local Bodies & Infrastructure Projects", "Mining Project Activity",
              "Coffee Pulping Activity", "Aqua Culture Activity", "Stand Alone DG Set"]
class ValidationError(ValueError): pass

def convenience_fee(kva):
    if kva < 250: return 0
    if kva <= 500: return 1000
    if kva <= 1000: return 2000
    return 5000

def inr(n):
    s = str(int(n))
    if len(s) > 3:
        h, t = s[:-3], s[-3:]
        parts = []
        while len(h) > 2: parts.insert(0, h[-2:]); h = h[:-2]
        if h: parts.insert(0, h)
        s = ",".join(parts + [t])
    return "₹" + s

def calculate(industry, consent, kva, acts, years=None):
    if industry not in INDUSTRIES: raise ValidationError("Choose a valid industry category.")
    if industry != "Stand Alone DG Set":
        raise ValidationError("Fee calculation is currently available only for Stand Alone DG Set.")
    if consent not in ("CTE", "CTO"): raise ValidationError("Choose CTE or CTO.")
    try: kva = float(kva)
    except (TypeError, ValueError): raise ValidationError("Enter a numeric DG rating.")
    if kva != kva or kva <= 0: raise ValidationError("DG rating must be greater than zero.")
    acts = [a for a in ("Water", "Air") if a in (acts or [])]
    if not acts: raise ValidationError("Select at least one Act.")
    mult = 2
    if consent == "CTO":
        if isinstance(years, bool) or (isinstance(years, float) and not years.is_integer()):
            raise ValidationError("Years must be a whole number.")
        try: years = int(str(years).strip())
        except (TypeError, ValueError): raise ValidationError("Years must be a whole number.")
        if years <= 0: raise ValidationError("Years must be at least 1.")
        mult = years
    else: years = None
    cf = convenience_fee(kva)
    water = cf * mult if "Water" in acts else 0
    air = cf * mult if "Air" in acts else 0
    return dict(industry=industry, consent=consent, kva=kva, cf=cf, years=years,
                acts=acts, water=water, air=air, total=water + air)
