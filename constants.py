from math import pi

# State parameters
THETA_MAX = pi
PHI_MAX = 2 * pi
LAMBDA_MAX = 2 * pi

# Register indices for the 3-qubit system: [Q, A, B]
ALICE_Q = 0  # The source qubit to teleport
ALICE_E = 1  # Alice's half of the Bell pair
BOB_E = 2    # Bob's half of the Bell pair