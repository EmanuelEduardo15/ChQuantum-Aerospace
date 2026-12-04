# ⚛️ ChQuantum Technologies

**Deterministic Signal, Field and Computational Optics Modulation**

**Inventor:** Emanuel Eduardo  
**Status:** Software Prototype (PoC) / Patent Pending  
**ORCID:** [0009-0005-0777-963X](https://orcid.org/0009-0005-0777-963X)

---

## 📖 1. Overview

**ChQuantum** is a deterministic mathematical framework based on the **Quadratic Double Projection Law ($K = A - B$)**. It explores geometric transformations, signal modulation, field trajectory control, and computational image processing.

This repository contains interactive HTML/JS software prototypes demonstrating applications in:
- Particle-beam dynamics and closed-loop feedback control (Accelerator Physics).
- Computational optics, ISP, and aspheric lens design.
- Aerospace flight stabilization and 6G telemetry.
- PCB signal integrity and electron flow.

---

## 🧮 2. Mathematical Foundation

The law is defined by the following quadratic projections:

$$
A = \frac{(C+K)^2}{4C}
$$

$$
B = \frac{(C-K)^2}{4C}
$$

The fundamental invariant is:

$$
K = A - B
$$

**Variables:**

*   **$C$ (Trajectory Distortion Parameter):** Governs the geometric configuration and curvature of the field (Closed Orbit).
*   **$K$ (Deviation Parameter):** Represents the dimensional deviation or perturbation experienced by a particle/signal in a non-isometric field (Beam Deviation).
*   **$A$ (Magnification Projection):** Positive quadratic projection (Outer Boundary).
*   **$B$ (Reduction Projection):** Complementary quadratic projection (Inner Boundary).

---

## 🚀 3. Core Modules

### 3.1. Particle Accelerator (Topological Stochastic Cooling)
**File:** `software/particle_accelerator.html`

An interactive particle-beam simulation using the HTML5 Canvas API. It explores beam dynamics and momentum damping based on the ChQuantum formulation.
*   **The Innovation:** Unlike standard stochastic cooling with fixed gains, this simulator uses a **closed-loop control architecture**. The damping force is dynamically calculated by the **Isometry Index** (\(I_c = \min(A,B) / \max(A,B)\)).
*   **Stopping Criterion:** When the beam stabilizes (Isometry approaches 1.0), the damping force naturally goes to zero, preventing unnecessary beam heating.
*   **Features:** Real-time visualization of beam expansion vs. stabilization, adjustable noise injection, and live monitoring of \(C\), \(K\), and Isometry.
*   **Results:** Successfully suppresses beam-size expansion and dampens RMS emittance over 500 turns.

![Accelerator Results](Image/ChQuantum_Topological_Control.PNG.PNG)

### 3.2. Computational Lenses & ISP
**File:** `software/Computational_lenses.html`

Applies the law to digital image processing and aspheric lens design. 
*   **$A$** controls magnification.
*   **$K$** acts as a visual noise reducer (preserving natural texture).
*   **$C$** controls geometric distortion (Fisheye/Barrel effects).
*   Explores 3D-printed aspheric lens prototypes and real-time iPhone camera tests.

### 3.3. PCB Signal Integrity
**File:** `software/electronics.html`

Simulates electron flow and signal integrity in PCBs. Investigates noise reduction and deterministic signal modulation in electronic architectures.

### 3.4. Drone Command Center
**File:** `software/drone_command.html`

Aerospace simulation exploring 6G telemetry, flight stabilization, and geometric signal modulation for UAVs.

---

## 🧪 4. Validation & Next Steps

### Current Status
This is a **Software Prototype**. The camera module has demonstrated empirical noise reduction and magnification. The particle accelerator module has proven mathematically the suppression of beam instability using a topological closed-loop controller.

### Roadmap
*   **Hardware Integration:** Porting DSP algorithms to C++ for ESP32/FPGA implementation.
*   **Optics:** Manufacturing and testing the 3D-printed aspheric lenses.
*   **Physics:** Validating the beam-tracking model in collaboration with accelerator physicists (FPGA feedback systems).

---

## 🛠 5. How to Test

1.  Clone the repository or download the HTML files.
2.  Open `index.html` or any file in the `software/` folder in a modern browser (Chrome, Safari, Edge).
3.  No external libraries or internet connection are required.
4.  *For the Accelerator:* Open `particle_accelerator.html`, toggle the **"ACTIVATE CHQUANTUM LAW"**, and increase the **"Noise Injection"** slider. Observe how the Isometry Index drops and the algorithm applies the correct amount of damping to stabilize the beam.

---

## 🤝 6. Collaboration & Contact

ChQuantum Technologies is seeking collaborations with aerospace engineers, optical engineers, electronics specialists, and scientific institutions (e.g., CERN, Fermilab, accelerator labs, MedTech).

**Contact:**  
**Emanuel Eduardo**  
Email: chandeeduardo15@gmail.com  
Phone / WhatsApp: +244 956 127 384  
ORCID: [0009-0005-0777-963X](https://orcid.org/0009-0005-0777-963X)

---

## 🔐 7. Intellectual Property

The Quadratic Double Projection Law and its engineering applications are part of the ChQuantum Technologies research project. Reproduction or commercial exploitation of protected inventions is subject to applicable intellectual property rights.

*Deterministic Mathematics. Computational Optics. Engineering Innovation.*
