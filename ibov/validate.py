from datetime import date

def missing_sessions(stored: list[date], expected: list[date]) -> list[date]:

    missing = []
    stored_set = set(stored)
    
    for trading_date in expected:
        if trading_date not in stored_set:
            missing.append(trading_date)

    missing.sort()
    return missing


