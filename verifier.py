import numpy as np
import random
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, DensityMatrix, state_fidelity
from qiskit.circuit.library import UGate
import constants

def run_verification():
    # 1. Prepare target
    theta = random.random() * constants.THETA_MAX
    phi = random.random() * constants.PHI_MAX
    lam = random.random() * constants.LAMBDA_MAX
    target_gate = UGate(theta, phi, lam)
    
    ref_qc = QuantumCircuit(1)
    ref_qc.append(target_gate, [0])
    target_rho = DensityMatrix.from_instruction(ref_qc)
    
    # 2. Build Teleportation Circuit
    qc = QuantumCircuit(3)
    qc.append(target_gate, [constants.ALICE_Q])
    qc.h(constants.ALICE_E)
    qc.cx(constants.ALICE_E, constants.BOB_E)
    qc.cx(constants.ALICE_Q, constants.ALICE_E)
    qc.h(constants.ALICE_Q)
    
    # 3. Mathematical Extraction
    sv = Statevector.from_instruction(qc)
    
    # Indices 0 and 4 correspond to |q=0, a=0, b=0> and |q=0, a=0, b=1>
    # This represents the Alice measured '00' outcome
    c0 = sv.data[0]
    c4 = sv.data[4]
    
    branch_coeffs = np.array([c0, c4])
    
    # Normalize the coefficients 
    norm = np.linalg.norm(branch_coeffs)
    bob_vec = branch_coeffs / norm
    
    # 4. Construct Density Matrix
    bob_rho = DensityMatrix(np.outer(bob_vec, bob_vec.conj()))
    
    # 5. Final Fidelity Check
    fidelity = state_fidelity(target_rho, bob_rho)

    return {
        "params": (theta, phi, lam),
        "fidelity": fidelity,
        "bob_matrix": bob_rho.data,
        "target_matrix": target_rho.data
    }