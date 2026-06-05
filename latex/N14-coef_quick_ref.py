def create_quick_reference():
    print("\n" + "="*80)
    print("MFCC QUICK REFERENCE GUIDE")
    print("="*80)
    
    quick_ref = """
MFCC 0  → OVERALL LOUDNESS (Energy level, voice activity)
MFCC 1  → SPECTRAL TILT (Bass vs Treble balance)
MFCC 2  → SPECTRAL CURVATURE (Peak vs Valley shape)  
MFCC 3  → FIRST FORMANT REGION (Vowel height)
MFCC 4  → MID-FREQUENCY BALANCE (Vowel backness)
MFCC 5  → SECOND FORMANT REGION (Vowel color)
MFCC 6  → HIGH-MID FREQUENCIES (Consonant information)
MFCC 7  → FINE SPECTRAL DETAILS (Voice quality)
MFCC 8  → VERY FINE DETAILS (Articulation precision)
MFCC 9  → SUBTLE VARIATIONS (Speaker traits)
MFCC 10 → MINUTE DETAILS (Environmental effects)
MFCC 11 → NOISE-LIKE FEATURES (Usually discarded)
MFCC 12 → ARTIFACTS (Typically ignored)

KEY INSIGHTS:
• MFCC 0-2: Broad spectral shape
• MFCC 3-6: Vowel and formant information  
• MFCC 7-9: Voice quality and fine details
• MFCC 10-12: Usually noise/artifacts
"""
    print(quick_ref)

create_quick_reference()
