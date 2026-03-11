import circuit_builder
import verifier

def execute_pipeline():
    """
    Main entry point for building and verifying the quantum teleportation circuit.
    """
    print("Constructing Teleportation Protocol...")
    protocol = circuit_builder.create_teleportation_protocol()
    
    print("Running Verification Simulation...")
    results = verifier.run_verification(protocol)
    
    print("\nTeleportation Success Verification (Expecting {'0': ...}):")
    print(results)

if __name__ == "__main__":
    execute_pipeline()