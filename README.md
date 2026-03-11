# Quantum Teleportation Verification Suite

This repository provides a robust numerical framework to simulate and verify the **Quantum Teleportation Protocol**. Utilizing **Qiskit**, the project constructs the circuit, applies a universal rotation to a source qubit, and verifies the fidelity of the teleported state on Bob’s side via density matrix reconstruction.

---

## Architecture

The implementation follows a modular design to separate circuit logic from mathematical verification:

* **`circuit_builder.py`**: Defines the core protocol circuit using `QuantumRegister` and `ClassicalRegister`. It implements the entangled resource preparation (Bell state) and the conditional corrections (X and Z gates).
* **`verifier.py`**: Handles the quantum state tomography simulation. It generates a random universal rotation ($U(\theta, \phi, \lambda)$), executes the teleportation, and calculates the state fidelity by comparing the target density matrix to Bob's reconstructed matrix.
* **`main.py`**: The entry point. It triggers the verification pipeline and outputs the fidelity metrics and density matrix comparisons.
* **`constants.py`**: Centralized configuration for qubit indexing and rotation parameters.

---

## Prerequisites

Ensure you have the following installed:

* Python 3.10+
* Qiskit (`pip install qiskit`)
* NumPy (`pip install numpy`)

---

## Execution

Run the verification pipeline to observe the fidelity output and matrix identity proof:

```bash
python main.py

```

### Expected Output

The script prints a detailed comparison between the target density matrix $\rho_{target}$ and Bob's density matrix $\rho_{bob}$. A fidelity of **1.0 (100%)** confirms the successful transfer of the quantum state.

---

## Technical Details

The verification logic relies on evaluating the partial state after Alice's measurement. Given the statevector $| \psi \rangle$ of the 3-qubit system:

$$| \psi \rangle = \sum_{i=0}^{7} c_i | i \rangle$$

The verifier isolates the coefficients $c_0$ and $c_4$ (corresponding to the measurement outcome '00' for Alice) to reconstruct Bob's resulting qubit state. The density matrix is then computed as:

$$\rho_{bob} = \frac{|\psi_{bob}\rangle\langle\psi_{bob}|}{\text{Tr}(|\psi_{bob}\rangle\langle\psi_{bob}|)}$$

