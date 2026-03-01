import numpy as np
import matplotlib.pyplot as plt

# --- SIMULATION ---
k = 250_000  # initial k (50 SOL * 5000 USDC)
x = 50.0     # initial SOL
y = 5000.0   # initial USDC

states = [(x, y, k)]  # track pool states

# simulate some trades and deposits
events = [
    ("trade",   10),    # someone buys 10 SOL
    ("trade",   5),     # someone buys 5 SOL
    ("trade",  -20),    # someone sells 20 SOL
    ("deposit", 50),    # someone deposits 50 SOL worth
    ("trade",   15),    # someone buys 15 SOL
    ("withdraw",20),    # someone withdraws 20 SOL worth
]

for event_type, amount in events:
    if event_type == "trade":
        x_new = x - amount          # buying SOL reduces x
        y_new = k / x_new           # maintain invariant
        # k unchanged
        
    elif event_type == "deposit":
        ratio = y / x               # current price ratio
        x_new = x + amount
        y_new = y + (amount * ratio)
        k = x_new * y_new           # k changes on deposit
        
    elif event_type == "withdraw":
        ratio = y / x
        x_new = x - amount
        y_new = y - (amount * ratio)
        k = x_new * y_new           # k changes on withdraw

    x, y = x_new, y_new
    states.append((x, y, k))

# --- PLOT ---
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# Plot 1: Pool states on the curve
ax1 = axes[0]
for i, (sx, sy, sk) in enumerate(states):
    # draw the curve for this k
    x_curve = np.linspace(max(1, sx * 0.3), sx * 3, 300)
    y_curve = sk / x_curve
    ax1.plot(x_curve, y_curve, 'b-', alpha=0.2)
    ax1.plot(sx, sy, 'ro', markersize=8)
    ax1.annotate(str(i), (sx, sy), textcoords="offset points", xytext=(5,5))

ax1.set_xlabel('SOL (x)')
ax1.set_ylabel('USDC (y)')
ax1.set_title('Pool States on Curve')
ax1.grid(True)

# Plot 2: Price over time (y/x)
ax2 = axes[1]
prices = [sy/sx for sx, sy, sk in states]
ax2.plot(prices, 'g-o')
ax2.set_xlabel('Event')
ax2.set_ylabel('Price (USDC per SOL)')
ax2.set_title('Price Over Time')
ax2.grid(True)

# Plot 3: k over time
ax3 = axes[2]
ks = [sk for sx, sy, sk in states]
ax3.plot(ks, 'purple', marker='o')
ax3.set_xlabel('Event')
ax3.set_ylabel('k value')
ax3.set_title('k Changes (deposits/withdrawals)')
ax3.grid(True)

plt.tight_layout()
plt.savefig('amm_behavior.png', dpi=150)
plt.show()
print("saved to amm_behavior.png")