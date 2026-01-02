import re

def getcards(text: str):
    if not text:
        return None

    # Regex: cc|mm|yy|cvv (message ထဲ စာတွေပါလည်း ရ)
    m = re.search(
        r'(\d{12,19})\s*[|:/\-\s]\s*(\d{1,2})\s*[|:/\-\s]\s*(\d{2,4})\s*[|:/\-\s]\s*(\d{3,4})',
        text
    )

    if not m:
        return None

    cc, mm, yy, cvv = m.groups()

    mm = mm.zfill(2)
    if len(yy) == 2:
        yy = "20" + yy

    return cc, mm, yy, cvv