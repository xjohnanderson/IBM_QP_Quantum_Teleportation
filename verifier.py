import random
from qiskit import QuantumCircuit, ClassicalRegister
from qiskit.circuit.library import UGate
from qiskit_aer import AerSimulator
from qiskit.result import marginal_distribution
import constants

def generate_random_state():
    """Generates a random UGate for state preparation."""
    return UGate(
        theta=random.random() * constants.THETA_MAX,
        phi=random.random() * constants.PHI_MAX,
        lam=random.random() * constants.LAMBDA_MAX,
    )

def run_verification(protocol_circuit):
    """
    Wraps the protocol with state initialization and inverse verification.
    """
    # Initialize the test environment
    random_gate = generate_random_state()
    
    # We extract registers from the existing protocol to ensure alignment
    qubit = protocol_circuit.qregs[0]
    ebit0 = protocol_circuit.qregs[1]
    ebit1 = protocol_circuit.qregs[2]
    a = protocol_circuit.cregs[0]
    b = protocol_circuit.cregs[1]
    
    test_circuit = QuantumCircuit(qubit, ebit0, ebit1, a, b)
    
    # Step A: Prepare the random state on the source qubit
    test_circuit.append(random_gate, qubit)
    test_circuit.barrier()

    # Step B: Inject the teleportation protocol
    test_circuit = test_circuit.compose(protocol_circuit)
    test_circuit.barrier()

    # Step C: Apply inverse to Bob's qubit to verify state transfer
    test_circuit.append(random_gate.inverse(), ebit1)
    
    result_reg = ClassicalRegister(1, constants.RESULT_CLASSICAL)
    test_circuit.add_register(result_reg)
    test_circuit.measure(ebit1, result_reg)

    # Simulation execution
    backend = AerSimulator()
    job = backend.run(test_circuit)
    statistics = job.result().get_counts()

    # Marginalize to check only the 'Result' register (index 2)
    return marginal_distribution(statistics, [2])