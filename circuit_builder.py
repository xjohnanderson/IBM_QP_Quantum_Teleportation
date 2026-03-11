from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
import constants

def create_teleportation_protocol():
    """
    Constructs the core Quantum Teleportation protocol circuit.
    """
    qubit = QuantumRegister(1, constants.QUBIT_NAME)
    ebit0 = QuantumRegister(1, constants.ALICE_EBIT_NAME)
    ebit1 = QuantumRegister(1, constants.BOB_EBIT_NAME)
    a = ClassicalRegister(1, constants.EBIT0_CLASSICAL)
    b = ClassicalRegister(1, constants.QUBIT_CLASSICAL)

    protocol = QuantumCircuit(qubit, ebit0, ebit1, a, b)

    # 1. Prepare the Entangled Resource (Bell State |phi+>)
    protocol.h(ebit0)
    protocol.cx(ebit0, ebit1)
    protocol.barrier()

    # 2. Alice's Operations (Bell Measurement)
    protocol.cx(qubit, ebit0)
    protocol.h(qubit)
    protocol.barrier()

    # 3. Measurement and Classical Transmission
    protocol.measure(ebit0, a)
    protocol.measure(qubit, b)
    protocol.barrier()

    # 4. Bob's Conditional Corrections
    with protocol.if_test((a, 1)):
        protocol.x(ebit1)
    with protocol.if_test((b, 1)):
        protocol.z(ebit1)
    
    return protocol