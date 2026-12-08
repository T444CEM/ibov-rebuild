from datetime import date

def missing_sessions(stored: list[date], expected: list[date]) -> list[date]:

    missing = []
    stored_set = set(stored)
    
    for trading_date in expected:
        if trading_date not in stored_set:
            missing.append(trading_date)

    missing.sort()
    return missing


def unexpected_sessions(stored: list[date], expected: list[date]) -> list[date]:
    
    unexpected_closes = []
    expected_set = set(expected)

    for trading_date in stored:
        if trading_date not in expected_set:
            unexpected_closes.append(trading_date)

    unexpected_closes.sort()
    return unexpected_closes


def big_moves(history: list[tuple[date, float]], threshold_pct: float) -> list[tuple[date, float]]:

    moves = []

    for i in range(1, len(history)):
        current_return = (history[i][1] / history[i - 1][1] - 1) * 100

        if abs(current_return) > threshold_pct:
            moves.append((history[i][0], current_return))

    return moves