def print_mfcc_meaning_table():
    print("=" * 80)
    print("COMPLETE MFCC COEFFICIENT MEANINGS")
    print("=" * 80)
    
    meanings = [
        {
            'coefficient': 'MFCC 0',
            'mathematical': 'DC component / Constant term',
            'physical': 'Overall average log-energy in MEL bands',
            'perceptual': 'Overall loudness or intensity',
            'speech_meaning': 'Voice activity detection, energy level',
            'example': 'High = loud sound, Low = quiet sound'
        },
        {
            'coefficient': 'MFCC 1',
            'mathematical': 'First cosine basis function',
            'physical': 'Spectral tilt or slope',
            'perceptual': 'Balance between low vs high frequencies',
            'speech_meaning': 'Voiced vs unvoiced sounds\nNasals vs fricatives',
            'example': 'Positive = bass-heavy, Negative = treble-heavy'
        },
        {
            'coefficient': 'MFCC 2', 
            'mathematical': 'Second cosine basis function',
            'physical': 'Spectral curvature or convexity',
            'perceptual': 'Presence of spectral peaks or valleys',
            'speech_meaning': 'Vowel formant structure\nPresence of resonances',
            'example': 'Positive = single peak, Negative = saddle shape'
        },
        {
            'coefficient': 'MFCC 3',
            'mathematical': 'Third cosine basis function', 
            'physical': 'First formant frequency region emphasis',
            'perceptual': 'Low-frequency spectral shape',
            'speech_meaning': 'Vowel height (/a/ vs /i/)\nFirst formant position',
            'example': 'High = low F1 (like /i/), Low = high F1 (like /a/)'
        },
        {
            'coefficient': 'MFCC 4',
            'mathematical': 'Fourth cosine basis function',
            'physical': 'Mid-frequency balance',
            'perceptual': 'Transition region between formants',
            'speech_meaning': 'Vowel backness (/u/ vs /i/)\nSecond formant onset',
            'example': 'Distinguishes front vs back vowels'
        },
        {
            'coefficient': 'MFCC 5',
            'mathematical': 'Fifth cosine basis function',
            'physical': 'Second formant region emphasis', 
            'perceptual': 'Vowel color and timbre',
            'speech_meaning': 'Vowel identity (/e/ vs /o/)\nSecond formant strength',
            'example': 'High = front vowel, Low = back vowel'
        },
        {
            'coefficient': 'MFCC 6',
            'mathematical': 'Sixth cosine basis function',
            'physical': 'High-mid frequency content',
            'perceptual': 'Consonant presence and type',
            'speech_meaning': 'Fricative vs stop distinction\nThird formant region',
            'example': 'High = strong high-freq content (like /s/)'
        },
        {
            'coefficient': 'MFCC 7',
            'mathematical': 'Seventh cosine basis function',
            'physical': 'Fine spectral structure',
            'perceptual': 'Voice quality and harmonic structure',
            'speech_meaning': 'Speaker characteristics\nVoice source effects',
            'example': 'Breathy vs pressed voice quality'
        },
        {
            'coefficient': 'MFCC 8',
            'mathematical': 'Eighth cosine basis function', 
            'physical': 'Very fine spectral details',
            'perceptual': 'Micro-prosodic features',
            'speech_meaning': 'Articulation precision\nCoarticulation effects',
            'example': 'Rapid spectral changes'
        },
        {
            'coefficient': 'MFCC 9',
            'mathematical': 'Ninth cosine basis function',
            'physical': 'Highest frequency resolution details',
            'perceptual': 'Subtle timbral variations', 
            'speech_meaning': 'Individual speaker traits\nIdiolect features',
            'example': 'Speaker-specific articulatory habits'
        },
        {
            'coefficient': 'MFCC 10',
            'mathematical': 'Tenth cosine basis function',
            'physical': 'Very fine spectral resolution',
            'perceptual': 'Minute acoustic details',
            'speech_meaning': 'Environmental noise effects\nRecording artifacts',
            'example': 'Room acoustics, microphone characteristics'
        },
        {
            'coefficient': 'MFCC 11',
            'mathematical': 'Eleventh cosine basis function',
            'physical': 'Extremely fine spectral details', 
            'perceptual': 'Sub-perceptual acoustic features',
            'speech_meaning': 'Usually contains mostly noise\nMay help with fine distinctions',
            'example': 'Random variations, quantization noise'
        },
        {
            'coefficient': 'MFCC 12',
            'mathematical': 'Twelfth cosine basis function',
            'physical': 'Finest spectral resolution',
            'perceptual': 'Effectively noise and artifacts',
            'speech_meaning': 'Typically discarded in recognition systems\nMostly contains irrelevant variations',
            'example': 'Background noise, computational artifacts'
        }
    ]
    
    for meaning in meanings:
        print(f"\n{meaning['coefficient']}:")
        print(f"  Mathematical: {meaning['mathematical']}")
        print(f"  Physical: {meaning['physical']}")
        print(f"  Perceptual: {meaning['perceptual']}")
        print(f"  Speech Meaning: {meaning['speech_meaning']}")
        print(f"  Example: {meaning['example']}")
        print("-" * 60)

print_mfcc_meaning_table()
