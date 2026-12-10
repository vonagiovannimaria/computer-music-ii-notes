def explain_correlation_problem():
    print("=== WHY CORRELATION IS A PROBLEM ===")
    print("\n1. NEIGHBORING BANDS ARE CORRELATED:")
    print("   - MEL filters overlap significantly")
    print("   - If band 5 has high energy, band 6 likely does too")
    print("   - This redundancy wastes computational resources")
    
    print("\n2. MACHINE LEARNING DIFFICULTIES:")
    print("   - Correlated features confuse classifiers")
    print("   - PCA and other methods assume decorrelated features") 
    print("   - More parameters needed to model correlated data")
    
    print("\n3. COMPACT REPRESENTATION:")
    print("   - We want fewer, more informative features")
    print("   - Decorrelated features = more information per coefficient")
    print("   - Allows us to discard higher coefficients with minimal loss")

explain_correlation_problem()
