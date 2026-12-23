from rules import can_create, order_status

LIMIT_CASES = [
    (2, 100, True),   # TC1
    (2, 99, False),   # TC2
]

SPECIAL_CASES = [
    (99, "on_hold"),   # TC3
    (100, "ready"),   # TC4
]
