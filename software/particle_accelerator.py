import numpy as np
import matplotlib.pyplot as plt

print("=== CHQUANTUM TOPOLOGICAL COOLING (TRUE LAW) ===\n")

# 1. Parâmetros Físicos
N_particulas = 100000 
N_voltas = 500
Q = 0.31 

# Estado inicial
x = np.random.normal(0, 0.5, N_particulas) 
xp = np.random.normal(0, 0.1, N_particulas)

# Matriz de Transporte (Simplética)
def matriz_transporte(Q):
    phi = 2 * np.pi * Q
    return np.array([[np.cos(phi), np.sin(phi)],
                     [-np.sin(phi), np.cos(phi)]])

M = matriz_transporte(Q)

historico_emitancia = []
historico_isometria = []

x_sim = x.copy()
xp_sim = xp.copy()

# Parâmetros base
ganho_base = 0.1 # Ganho máximo do amortecedor

for volta in range(N_voltas):
    # 1. Movimento Linear
    x_novo = M[0,0]*x_sim + M[0,1]*xp_sim
    xp_novo = M[1,0]*x_sim + M[1,1]*xp_sim
    
    x_sim = x_novo
    xp_sim = xp_novo

    # ==========================================
    # 2. A SUA LEI NO CONTROLO (Isometria)
    # ==========================================
    media_x = np.mean(x_sim)
    media_xp = np.mean(xp_sim)
    
    # O desvio K do feixe (tamanho do feixe)
    K_feixe = np.std(x_sim)
    
    # O centro C (evitar divisão por zero)
    C_feixe = max(abs(media_x), 0.1)
    
    # Fronteiras A e B
    A = ((C_feixe + K_feixe) ** 2) / (4 * C_feixe)
    B = ((C_feixe - K_feixe) ** 2) / (4 * C_feixe)
    
    # A Isometria (1.0 = feixe perfeito, 0.0 = caos)
    isometria = np.minimum(A, B) / (np.maximum(A, B) + 1e-8)
    historico_isometria.append(isometria)
    
    # O GANHO É DITADO PELA SUA LEI
    # Se a isometria for baixa, a lei aplica mais força. Se for alta, protege o feixe.
    ganho_dinamico = ganho_base * (1.0 - isometria) 
    
    # 3. Aplicar o Kick (Stochastic Cooling controlado pela Lei)
    xp_sim -= ganho_dinamico * (xp_sim - media_xp)
    
    # 4. Calcular Emitância
    x2 = np.mean(x_sim**2)
    xp2 = np.mean(xp_sim**2)
    xxp = np.mean(x_sim * xp_sim)
    
    emitancia_rms = np.sqrt(x2 * xp2 - xxp**2)
    historico_emitancia.append(emitancia_rms)

# Gráfico Duplo
fig, ax1 = plt.subplots(figsize=(10, 6))

color1 = '#00ffcc'
ax1.set_xlabel('Turn Number', fontsize=12)
ax1.set_ylabel('RMS Emittance (mm-mrad)', color=color1, fontsize=12)
ax1.plot(historico_emitancia, color=color1, linewidth=2, label='RMS Emittance (Damped by Law)')
ax1.tick_params(axis='y', labelcolor=color1)
ax1.grid(True, alpha=0.2)

# Eixo 2 para a Isometria
ax2 = ax1.twinx()  
color2 = '#ffaa00'
ax2.set_ylabel('Isometry Index (Ic)', color=color2, fontsize=12)
ax2.plot(historico_isometria, color=color2, linewidth=1.5, linestyle='--', label='Isometry (Ic)')
ax2.tick_params(axis='y', labelcolor=color2)
ax2.set_ylim(0, 1.1) # Isometria vai de 0 a 1

plt.title('Beam Emittance Damping Controlled by Topological Identity (K=A-B)', fontsize=14)
fig.tight_layout()
plt.show()
