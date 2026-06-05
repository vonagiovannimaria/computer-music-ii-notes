declare name        "4BANDE";
declare author      "Giovanni Maria Vona";
declare license     "GMV4";

//==================================
// Banco di filtri con controllo di guadagno, frequenza e larghezza di banda (fattore di qualità) //
//==================================

import("stdfaust.lib");

// Banda n.1
gain1 = hslider("Banda 1: Guadagno [unit: dB] [style: knob]", 0, -12, 12, 0.01) : si.smoo;
freq1 = hslider("Banda 1: Frequenza [unit: Hz] [style: knob]", 120, 20, 20000, 1) : si.smoo;
q1    = hslider("Banda 1: Q [style: knob]", 1, 0.001, 25, 0.001) : si.smoo;
bw1   = freq1 / q1;

// Banda n.2
gain2 = hslider("Banda 2: Guadagno [unit: dB] [style: knob]", 0, -12, 12, 0.01) : si.smoo;
freq2 = hslider("Banda 2: Frequenza [unit: Hz] [style: knob]", 540, 20, 20000, 1) : si.smoo;
q2    = hslider("Banda 2: Q [style: knob]", 1, 0.001, 25, 0.001) : si.smoo;
bw2   = freq2 / q2;

// Banda n.3
gain3 = hslider("Banda 3: Guadagno [unit: dB] [style: knob]", 0, -12, 12, 0.01) : si.smoo;
freq3 = hslider("Banda 3: Frequenza [unit: Hz] [style: knob]", 1320, 20, 20000, 1) : si.smoo;
q3    = hslider("Banda 3: Q [style: knob]", 1, 0.001, 25, 0.001) : si.smoo;
bw3   = freq3 / q3;

// Banda n.4
gain4 = hslider("Banda 4: Guadagno [unit: dB] [style: knob]", 0, -12, 12, 0.01) : si.smoo;
freq4 = hslider("Banda 4: Frequenza [unit: Hz] [style: knob]", 2600, 20, 20000, 1) : si.smoo;
q4    = hslider("Banda 4: Q [style: knob]", 1, 0.001, 25, 0.001) : si.smoo;
bw4   = freq4 / q4;

// Banco
bank = hgroup("4BANDE", _ 
  : vgroup("Filtro 1", fi.peak_eq(gain1, freq1, bw1) * (-1 * checkbox("Mute") + 1))
  : vgroup("Filtro 2", fi.peak_eq(gain2, freq2, bw2))
  : vgroup("Filtro 3", fi.peak_eq(gain3, freq3, bw3))
  : vgroup("Filtro 4", fi.peak_eq(gain4, freq4, bw4))
  : _);

process = _ : bank;

