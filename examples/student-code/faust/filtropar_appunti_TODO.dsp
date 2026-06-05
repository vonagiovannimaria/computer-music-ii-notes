declare name        "4BANDE";
declare author      "Giovanni Maria Vona";
declare license     "GMV4";

import("stdfaust.lib");

filter(n, nfilters) = fi.peak_eq(gain, freq, bw)
    with
    {
        m = n + 1;
        // fstep = ((ma.SR) / 2.0) / nfilters;
        fstep = 24000 / nfilters;
        deffreq = n * fstep + 300;
        gain = hslider("Banda %m: Guadagno [unit: dB] [style: knob]", 0, -12, 12, 0.01) : si.smoo;
        freq = hslider("Banda %m: Frequenza [unit: Hz] [style: knob] [scale: log]", deffreq, 20, 20500, 1) : si.smoo;
        q = hslider("Banda %m: Q [style: knob]", 1, 0.001, 25, 0.001) : si.smoo;
        bw = freq / q;
    };

n = 0;

bank(nfilters) = _ <: par(n, nfilters, vgroup("Filtro %n", filter(n, nfilters) * (-1 * checkbox("Mute") + 1))) :> _ / nfilters : _;

process = hgroup("Filtri", bank(6));

// ritardo variabile, valore di ritardo controllabile senza zip noise (filtro di media fdl)(fractional delay lines)
// no controllo continuo della linea di ritardo (scatti di campione in campione), ma ritardi frazionari, quindi: quando un valore del delay sta in mezzo a due campioni, l'uscità sarà un'interpolazione lineare tra i due campioni.
// se il numero di campioni di riitardo è un numero frazionario, la parte decimale sarà l'interpolazione lineare tra il campione e il campione precedente (ossia: x0 (relativo a campione 0) * (1 - frac) + x1 (relativo a campione successivo) * frac)
// applicazioni: harmonizer, spazialiazzazione
// funzioni di interpolazione possibili (utili in applicazioni più complesse dei delay): lineare, hermitiana, lagrangiana (fatta con due campioni, non uno solo)...
// --------------------------------------------------------------------------------//
// DA FARE (molto opzionale): SCRIPT DI PYTHON DI INTERPOLAZIONE HERMITIANA E INTERPOLAZIONE LAGRANGIANA
// --------------------------------------------------------------------------------//
//inizio discorso su spazializzazione: architettura, geometria, considerazioni, calcolo suono riflesso e riflessioni fino a riflessioni di n ordine
// DA FARE (per forza): spazializzatore in faust (una roba che gli inserisci coordinate polari di una sorgente puntiforme e ti spazializza suono diretto e riflessioni di primo ordine senza soffitto e pavimento (opzionale rete di all-pass per secondo ordine), ottimizzato per ascolto al centro della stanza e 8 altoparlanti)
// chicca: tratta il padiglione dell'orecchio esterno per sorgenti posteriori come un filtro passa-basso a 2kHz
