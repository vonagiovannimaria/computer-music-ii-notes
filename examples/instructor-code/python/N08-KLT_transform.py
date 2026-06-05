def explain_kl_theory():
    print("\n=== THE DEEP MATHEMATICAL REASON ===")
    print("\nThe DCT-II approximates the Karhunen-Loève Transform (KLT)")
    print("KLT is OPTIMAL for decorrelating signals with this covariance structure:")
    print("   Covariance[i,j] = ρ^|i-j|  (where ρ ≈ 0.9 for MEL energies)")
    
    print("\nFor such highly correlated signals:")
    print("• DCT comes within 1% of KLT performance")
    print("• DCT is data-independent (same basis for all signals)")
    print("• DCT is computationally efficient O(N log N)")
    
    print("\nThink of DCT as finding the 'natural coordinates' for spectral shapes")

explain_kl_theory()
