// Simplest working fractional delay with linear interpolation

declare name "Simple Fractional Delay";
declare author "Nicola Bernardini (vibe coded by DeepSeek)";
declare version "1.0";

import("stdfaust.lib");

clamp(x, lo, hi) = max(lo, min(hi, x));
fractional_delay_simple(delay, input) = output
with {
    int_delay = int(delay);
    frac = delay - int_delay;
    x0 = input @ int_delay;
    x1 = input @ (int_delay + 1);
    output = x0 * (1 - frac) + x1 * frac;
};

process = hgroup("simple FDL", _ <: _, fractional_delay_simple(clamp(vslider("del [unit:smp]", 40250.3, 10, 96000, 0.01) : si.smoo, 10, 96000), _) :> _ * vslider("dry", 0.5, 0, 1, 0.001) + _ * vslider("wet", 0.5, 0, 1, 0.001));