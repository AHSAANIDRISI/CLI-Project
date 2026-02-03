import threading
import time
import sys

# =========================================================
# MOCK KOTAK NEO API FUNCTIONS
# =========================================================
def get_ltp(symbol):
    return round(2500 + (time.time() % 30), 2)

def place_market_order(symbol, side, quantity):
    print(f"\n[ORDER] Market {side} {quantity} {symbol}")
    return "MARKET_ORDER_ID"

def place_sl_order(symbol, side, quantity, price):
    print(f"[ORDER] SL placed at {price}")
    return "SL_ORDER_ID"

def place_target_order(symbol, side, quantity, price):
    print(f"[ORDER] Target placed at {price}")
    return "TARGET_ORDER_ID"

def cancel_order(order_id):
    print(f"[ORDER] Cancelled -> {order_id}")


# =========================================================
# SAFE INPUT FUNCTIONS
# =========================================================
def safe_int_input(prompt):
    while True:
        val = input(prompt).strip()
        if val.isdigit():
            return int(val)
        print("❌ Enter a valid integer.")

def safe_float_input(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("❌ Enter a valid number.")

def safe_side_input(prompt):
    while True:
        val = input(prompt).strip().upper()
        if val in ["B", "S"]:
            return val
        print("❌ Enter B or S only.")


# =========================================================
# LIVE LTP DISPLAY (PAUSABLE)
# =========================================================
def live_ltp(symbol, stop_event, pause_event):
    while not stop_event.is_set():
        if not pause_event.is_set():
            ltp = get_ltp(symbol)
            sys.stdout.write(f"\rCurrent LTP ({symbol}): {ltp}   ")
            sys.stdout.flush()
        time.sleep(1)


# =========================================================
# TRADE MANAGEMENT WITH OCO
# =========================================================
def manage_trade(symbol, side, quantity, sl_points, target_points):
    entry_price = get_ltp(symbol)

    if side == "B":
        sl_price = entry_price - sl_points
        target_price = entry_price + target_points
        exit_side = "S"
    else:
        sl_price = entry_price + sl_points
        target_price = entry_price - target_points
        exit_side = "B"

    place_market_order(symbol, side, quantity)
    sl_id = place_sl_order(symbol, exit_side, quantity, sl_price)
    tgt_id = place_target_order(symbol, exit_side, quantity, target_price)

    while True:
        ltp = get_ltp(symbol)

        if side == "B":
            if ltp <= sl_price:
                print(f"\n[EXIT] SL Hit for {symbol}")
                cancel_order(tgt_id)
                break
            if ltp >= target_price:
                print(f"\n[EXIT] Target Hit for {symbol}")
                cancel_order(sl_id)
                break
        else:
            if ltp >= sl_price:
                print(f"\n[EXIT] SL Hit for {symbol}")
                cancel_order(tgt_id)
                break
            if ltp <= target_price:
                print(f"\n[EXIT] Target Hit for {symbol}")
                cancel_order(sl_id)
                break

        time.sleep(1)

    print(f"[INFO] Trade closed for {symbol}")


# =========================================================
# MAIN CLI LOOP
# =========================================================
def main():
    print("=== Kotak Neo CLI Trader ===")

    while True:
        symbol = input("\nWhich symbol to enter?: ").strip().upper()

        stop_event = threading.Event()
        pause_event = threading.Event()

        ltp_thread = threading.Thread(
            target=live_ltp,
            args=(symbol, stop_event, pause_event),
            daemon=True
        )
        ltp_thread.start()

        # 🔴 Pause LTP updates while taking inputs
        pause_event.set()

        side = safe_side_input("\nB/S?: ")
        quantity = safe_int_input("Quantity?: ")
        sl_points = safe_float_input("SL points?: ")
        target_points = safe_float_input("Target points?: ")

        # ▶ Resume LTP (optional, but clean)
        pause_event.clear()

        stop_event.set()

        trade_thread = threading.Thread(
            target=manage_trade,
            args=(symbol, side, quantity, sl_points, target_points),
            daemon=True
        )
        trade_thread.start()

        print("\n[READY] Enter next trade immediately.")


# =========================================================
# ENTRY POINT
# =========================================================
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting safely...")

