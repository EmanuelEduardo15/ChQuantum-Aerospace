
import numpy as np
import matplotlib.pyplot as plt

# =====================================================
# CHQUANTUM TECHNOLOGIES
# DPQ-BASED BEAM STABILIZATION SIMULATION
# =====================================================

print("CHQUANTUM ACCELERATOR: DPQ FEEDBACK SIMULATION")
print("=" * 55)

# 1. PHYSICAL PARAMETERS
np.random.seed(42)

N_particles = 1000
N_turns = 500
Q = 0.31  # Betatron tune

# Initial beam conditions
x = np.random.normal(0, 0.5, N_particles)
xp = np.random.normal(0, 0.05, N_particles)

def magnetic_noise():
    return np.random.normal(0, 0.02, N_particles)

cos_q = np.cos(2 * np.pi * Q)
sin_q = np.sin(2 * np.pi * Q)

# =====================================================
# 2. WITHOUT DPQ FEEDBACK
# =====================================================

history_without = []

x_without = x.copy()
xp_without = xp.copy()

for turn in range(N_turns):

    xp_without += magnetic_noise()

    x_new = x_without * cos_q + xp_without * sin_q
    xp_new = -x_without * sin_q + xp_without * cos_q

    x_without = x_new
    xp_without = xp_new

    history_without.append(np.std(x_without))

# =====================================================
# 3. WITH DPQ-BASED FEEDBACK DAMPING
# =====================================================

history_with = []

x_with = x.copy()
xp_with = xp.copy()

buffer_C = np.zeros(10)
sum_C = 0.0
index_C = 0

for turn in range(N_turns):

    xp_with += magnetic_noise()

    # Central reference (C)
    C = np.mean(x_with)

    sum_C -= buffer_C[index_C]
    buffer_C[index_C] = C
    sum_C += C

    index_C = (index_C + 1) % 10
    C_filtered = sum_C / 10

    # Dimensional deviation (K)
    K = x_with - C_filtered

    # Quadratic Double Projection
    base = max(abs(C_filtered), 0.1)

    A = ((base + K) ** 2) / (4 * base)
    B = ((base - K) ** 2) / (4 * base)

    # Isometric quality factor
    iso = np.minimum(A, B) / (
        np.maximum(A, B) + 1e-8
    )

    # Feedback damping
    kick = np.where(
        iso < 0.85,
        -0.05 * xp_with,
        0
    )

    xp_with += kick

    # Beam transport
    x_new = x_with * cos_q + xp_with * sin_q
    xp_new = -x_with * sin_q + xp_with * cos_q

    x_with = x_new
    xp_with = xp_new

    history_with.append(np.std(x_with))

# =====================================================
# 4. SCIENTIFIC COMPARISON GRAPH
# =====================================================

plt.figure(figsize=(12, 7))

plt.plot(
    history_without,
    color='#e53935',
    linewidth=2,
    label='Without DPQ Feedback'
)

plt.plot(
    history_with,
    color='#00a6a6',
    linewidth=2,
    label='With DPQ-Based Feedback Damping'
)

plt.title(
    'Beam Dynamics Simulation: Feedback Damping Comparison',
    fontsize=15,
    fontweight='bold'
)

plt.xlabel('Revolution Turns', fontsize=12)
plt.ylabel('Beam Size (Standard Deviation)', fontsize=12)

plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(
    'ChQuantum_DPQ_Accelerator_Results.png',
    dpi=300,
    bbox_inches='tight'
)

plt.show()

# =====================================================
# 5. QUANTITATIVE RESULTS
# =====================================================

initial_size = history_without[0]
final_without = history_without[-1]
final_with = history_with[-1]

print("\n========== SIMULATION RESULTS ==========")

print(f"Initial beam size:       {initial_size:.6f}")
print(f"Final size without DPQ:  {final_without:.6f}")
print(f"Final size with DPQ:     {final_with:.6f}")

if final_without > 0:
    reduction = (
        (final_without - final_with)
        / final_without
    ) * 100

    print(f"Relative size difference: {reduction:.2f}%")

print("\nSimulation completed.")
print("Results saved as PNG.")
