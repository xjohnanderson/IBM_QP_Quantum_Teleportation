import verifier
import numpy as np

def execute_pipeline():
    print("Performing Quantum State Tomography (Identity Branch)...")
    data = verifier.run_verification()
    
    theta, phi, _ = data["params"]
    np.set_printoptions(precision=4, suppress=True)

    print("\n" + "="*60)
    print(f"         QUANTUM STATE TRANSFER: NUMERICAL PROOF")
    print("="*60)
    print(f"INPUT ROTATION: θ={theta:.4f}, φ={phi:.4f}")
    print("-" * 60)
    
    print("ALICE'S INPUT (ρ_target):")
    print(data["target_matrix"])
    
    print("\nBOB'S RECONSTRUCTED (ρ_bob):")
    print(data["bob_matrix"])
    
    print("-" * 60)
    # 1.0 Fidelity proves the complex numbers match perfectly
    print(f"STATE FIDELITY: {data['fidelity'] * 100:.6f}%")
    print("="*60)
    
    # Double-check the matrix elements directly
    if np.allclose(data["target_matrix"], data["bob_matrix"], atol=1e-8):
        print("[VERDICT] PROVEN: The complex density matrices are identical.")
        print("This confirms the phase and probability were transferred.")
    else:
        print("[VERDICT] FAILED: Numerical deviation in state transfer.")

if __name__ == "__main__":
    execute_pipeline()