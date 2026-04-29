def calculate_position_size():
    print("--- INSTITUTIONAL RISK MANAGER ---")
    
    # Your hardcoded parameters
    capital = 100000
    risk_percentage = 0.0025  # 0.25%
    max_loss_usd = capital * risk_percentage
    
    print(f"System: Max Allowed Risk is ${max_loss_usd:.2f}")
    print("----------------------------------")
    
    # Input trade parameters
    entry_price = float(input("Enter Trade Entry Price ($): "))
    stop_loss = float(input("Enter Stop Loss Price ($): "))
    
    # Calculate Risk per Unit
    risk_per_unit = abs(entry_price - stop_loss)
    
    if risk_per_unit == 0:
        print("Error: Entry and Stop Loss cannot be the same.")
        return

    # Calculate exactly how much to buy
    position_size = max_loss_usd / risk_per_unit
    
    # Print the execution orders
    print("\n--- EXECUTION PARAMETERS ---")
    print(f"Position Size: {position_size:.2f} units")
    print(f"Capital at Risk: ${max_loss_usd:.2f}")
    
    # Calculate Take Profit based on 1:2 R:R
    if entry_price > stop_loss: # Long Trade
        take_profit = entry_price + (risk_per_unit * 2)
        print(f"Target Take Profit Price: ${take_profit:.2f} (+ $500)")
    else: # Short Trade
        take_profit = entry_price - (risk_per_unit * 2)
        print(f"Target Take Profit Price: ${take_profit:.2f} (+ $500)")
    
    # Calculate Risk/Reward Ratio
    reward_per_unit = abs(take_profit - entry_price)
    risk_reward_ratio = reward_per_unit / risk_per_unit
    
    print(f"\n--- RISK/REWARD ANALYSIS ---")
    print(f"Risk per Unit: ${risk_per_unit:.2f}")
    print(f"Reward per Unit: ${reward_per_unit:.2f}")
    print(f"Risk/Reward Ratio: 1:{risk_reward_ratio:.1f}")

# Run the system
if __name__ == "__main__":
    calculate_position_size()