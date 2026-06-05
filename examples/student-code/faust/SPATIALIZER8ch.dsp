declare name "SPATIALIZER8ch";
declare author "Giovanni Maria Vona";
declare copyright "(c)Giovanni Maria Vona";
declare version "1.00";
declare license "GMV4";

// -------------------------------------------- //
// Spazializzatore multicanale:                                                                      //
// - Dimensioni della stanza virtuale e distanza ascoltatore-diffusori programmabili;                //
// - Numero diffusori: 8;                                                                            //
// - Diffusori equidistanti disposti lungo una circonferenza di raggio "radius" e centro "center";   //
// - "center" coincide con il centro di simmetria del quadrilatero con lati "roomX" e "roomY";       //
// - Tracker della sorgente puntiforme con coordinate cartesiane/polari;                             //
// - Fractional delay lines con interpolazione di Lagrange -o di Hermite (selezionabile da switch)-; //
// - Simulazione riflessioni del primo ordine reali con coefficiente di assorbimento programmabile;  //
// - Riflessioni del secondo ordine simulate con una rete di filtri all-pass.                        //
// -- Nota: Speaker Height coincide con altezza punto d'ascolto
// -------------------------------------------- //

import("stdfaust.lib");

// velocità del suono nell'aria
c = 343; // metri/secondo

// dimesioni della stanza virtuale
roomX = hgroup("[2]Setting", 
    hgroup("Room Size", 
        hslider("Room x[unit:m]",6,1,15,0.01)))  // metri
            : si.smoo;
roomY = hgroup("[2]Setting", 
    hgroup("Room Size", 
        vslider("Room y[unit:m]",8,1,15,0.01))) // metri
            : si.smoo; 
roomZ = hgroup("[2]Setting", 
    hgroup("Room Size", 
        vslider("Room z[unit:m]",2.5,1,4,0.01))) // metri
            : si.smoo; 

// coordinate cartesiane del punto d'ascolto
center_X = 0;
center_Y = 0;
center_Z = hslider("Ears Height",1.3,0.4,2.2,0.01) 
        : si.smoo; // variabile non utilizzata per il momento

// distanza tra punto d'ascolto e diffusori
radius_raw = hgroup("[2]Setting", 
    hgroup("Speaker Position", 
        vslider("Speaker Distance[unit:m]",2,0.3,15,0.1))) // metri
            : si.smoo; 
radius_max = min(roomX/2, roomY/2) - 0.1;
radius = radius_raw,radius_max : min;
// numero di diffusori --- feature scartata
// nspeakers_sel = hslider("Numero di diffusori[style:knob]",8,4,24,1);
// nspeakers = int(nspeakers_sel);

// coordinate cartesiane degli estremi della stanza virtuale
minroomX = -1 * (roomX / 2);
maxroomX = roomX / 2;
minroomY = -1 * (roomY / 2);
maxroomY = roomY / 2;

// posizione sorgente (slider cartesiani)
srcX_cart = hgroup("[1]Source Position", 
    hgroup("[1]Cartesian Coordinates", 
        hslider("Source x[unit:m]",0,-7.5,7.5,0.01))) 
            : si.smoo;
srcY_cart = hgroup("[1]Source Position", 
     hgroup("[1]Cartesian Coordinates", 
        vslider("Source y[unit:m]",3,-7.5,7.5,0.01))) 
            : si.smoo;
srcZ_cart = hgroup("[1]Source Position", 
    hgroup("[3]Height", 
        vslider("Source z[unit:m]",1.3,0,4,0.01))) 
            : si.smoo;
// posizione sorgente (slider polari)
rho = hgroup("[1]Source Position", 
    hgroup("[2]Polar Coordinates", 
        vslider("Source ρ[unit:m]",3,0,7.5,0.01))) // con rho cappato a 7.5 perdo controllo negli angoli della stanza ma lascio per comodità 
            : si.smoo;
az  = hgroup("[1]Source Position", 
    hgroup("[2]Polar Coordinates", 
        hslider("Source θ[unit:deg]",0,-180,180,0.1))) 
            : si.smoo;
// el  = hgroup("[1]Source Position", 
//    hgroup("[2]Polar Coordinates", 
//        hslider("Source φ[unit:deg]",0,-90,90,0.1))) 
//            : si.smoo;

az_rad = az * ma.PI/180;

srcX_pol = rho * sin(az_rad);
srcY_pol = rho * cos(az_rad);

trackerMode = hgroup("[1]Source Position", 
    checkbox("[4]Use Polar Tracker"));

srcX_sel = select2(trackerMode, srcX_cart, srcX_pol);
srcY_sel = select2(trackerMode, srcY_cart, srcY_pol);

// clipping dinamico per non far uscire la sorgente dalla stanza
// N.B.: implementato auto-mute per config. impossibili ma resta
//       clip dinamico per quando viene disattivato            
srcX = srcX_sel : max(minroomX) : min(maxroomX) : si.smoo;
srcY = srcY_sel : max(minroomY) : min(maxroomY) : si.smoo;
srcZ = srcZ_cart : max(0) : min(roomZ) : si.smoo; // non si sa mai

// posizione diffusori
deg2rad(x) = x * ma.PI / 180;
// --------------------------------------------------------- //
speakerAngle(i) = deg2rad(22.5 + i*45);
// --------------------------------------------------------- //
spkX(i) = center_X + radius * sin(speakerAngle(i)); 
spkY(i) = center_Y + radius * cos(speakerAngle(i)); 
// --------------------------------------------------------- //
spkZ_slider = hgroup("[2]Setting", 
    hgroup("Speaker Position", 
        vslider("Speaker Height[unit:m]",1.3,0.4,2.2,0.01))) : si.smoo;
spkZ(i) = spkZ_slider;

// distanza sorgente-diffusori
// d = sqrt((srcX - spkX)^2 + (srcY - spkY)^2 + (srcZ - spkZ)^2)
dist_x(i) = srcX - spkX(i);
dist_y(i) = srcY - spkY(i);
dist_z(i) = srcZ - spkZ(i);
dist(i) = sqrt(dist_x(i)*dist_x(i) + dist_y(i)*dist_y(i) + dist_z(i)*dist_z(i));

// delay in campioni
delay_sec(i) = dist(i) / c;
delay_smpls(i) = delay_sec(i) * ma.SR;

// attenuazione distanza (gain = 1/d)
gain(i) = 1 / max(dist(i),0.001);

// buffer delay
max_delay = int(ma.SR*0.28); // 280ms

// fractional delay line
delay_int(i) = int(delay_smpls(i)); // N.B.: comportamento sbagliato se delay_smpls negativo (di fatto impossibile, quindi lascio)
delay_frac(i) = delay_smpls(i) - delay_int(i);

// --------------------------------------------- //
// ---------- INTERPOLAZIONI FDL --------------- //
// --------------------------------------------- //
interp_mode = hgroup("[4]Misc", // switch Lagrange3/cubicHermite
    checkbox("[1]Use Hermite Interpolation in FDL (Off = Lagrange)"));

// clamp di sicurezza: evita problemi se 0 <= delay < 1 o delay >= max_delay
safe_delay_index(d) = max(1, min(max_delay-3, d));
// ----------- Algoritmo Lagrange 3 ------------ //
N = 3; // Lagrange ordine 3 (interpola 4 campioni)
xCoordsList = (0,1,2,3);
lagrangeFDL(i) =
    interp_X, yCoords
    : it.lagrangeInterpolation(N,xCoordsList)
with{
    mu = delay_frac(i);
    interp_X = 1 + mu;
    yCoords = _ <: 
        de.delay(max_delay, safe_delay_index(delay_int(i) - 1)),
        de.delay(max_delay, safe_delay_index(delay_int(i))),
        de.delay(max_delay, safe_delay_index(delay_int(i) + 1)),
        de.delay(max_delay, safe_delay_index(delay_int(i) + 2));
};
// mu ∈ [0,1)
// interp_X = 1 + mu per Lagrange con punti (0,1,2,3)
// --------------------------------------------- //
// ---------- Algoritmo Hermite Cubico --------- //
cubicHermite(y0, y1, y2, y3, mu) =
    h00*y1 + h10*m1 + h01*y2 + h11*m2
with{

    // tangenti stimate tramite differenze finite
    m1 = 0.5 * (y2 - y0);
    m2 = 0.5 * (y3 - y1);

    // basi di Hermite
    h00 = 2*mu*mu*mu - 3*mu*mu + 1;
    h10 = mu*mu*mu - 2*mu*mu + mu;
    h01 = -2*mu*mu*mu + 3*mu*mu;
    h11 = mu*mu*mu - mu*mu;
};

hermiteFDL(i) = cubicHermite(
    de.delay(max_delay, safe_delay_index(delay_int(i) - 1)),
    de.delay(max_delay, safe_delay_index(delay_int(i))),
    de.delay(max_delay, safe_delay_index(delay_int(i) + 1)),
    de.delay(max_delay, safe_delay_index(delay_int(i) + 2)),
    delay_frac(i)
);
 // ---------------------------------------------------------- //
interpolatedFDL_dP(i) = 
    select2(interp_mode, 
            lagrangeFDL(i),
            hermiteFDL(i)
    );

// percorso suono diretto
directPath(i) = 
    interpolatedFDL_dP(i) 
    : *(gain(i));

// ------------------------------------------------------ //
// riflessioni del primo ordine ------------------------- //
// nuove distanze --------------------------------------- //
er_A_X = srcX;                            // ------------ // ----------------- //
er_A_Y = srcY + (2 * (maxroomY - srcY));  // ------------ //  PARETE FRONTALE  //
er_A_Z = srcZ;                            // ------------ // ----------------- //
er_B_X = srcX + (2 * (maxroomX - srcX));  // ------------ // ----------------- //
er_B_Y = srcY;                            // ------------ //   PARETE DESTRA   //
er_B_Z = srcZ;                            // ------------ // ----------------- //
er_C_X = srcX;                            // ------------ // ----------------- //
er_C_Y = srcY - (2 * (srcY - minroomY));  // ------------ // PARETE POSTERIORE //
er_C_Z = srcZ;                            // ------------ // ----------------- //
er_D_X = srcX - (2 * (srcX - minroomX));  // ------------ // ----------------- //
er_D_Y = srcY;                            // ------------ //  PARETE SINISTRA  //
er_D_Z = srcZ;                            // ------------ // ----------------- //
er_E_X = srcX;                            // ------------ // ----------------- //
er_E_Y = srcY;                            // ------------ //      SOFFITTO     //
er_E_Z = srcZ + (2 * (roomZ - srcZ));     // ------------ // ----------------- //
er_F_X = srcX;                            // ------------ // ----------------- //
er_F_Y = srcY;                            // ------------ //     PAVIMENTO     //
er_F_Z = -srcZ;                           // ------------ // ----------------- //

// distanza tra prime riflessioni e diffusori
er_A_dist_x(i) = er_A_X - spkX(i);
er_A_dist_y(i) = er_A_Y - spkY(i);
er_A_dist_z(i) = er_A_Z - spkZ(i);
er_A_dist(i) = sqrt(er_A_dist_x(i)*er_A_dist_x(i) 
    + er_A_dist_y(i)*er_A_dist_y(i) 
    + er_A_dist_z(i)*er_A_dist_z(i));
// ------------------------------------------- //
er_B_dist_x(i) = er_B_X - spkX(i);
er_B_dist_y(i) = er_B_Y - spkY(i);
er_B_dist_z(i) = er_B_Z - spkZ(i);
er_B_dist(i) = sqrt(er_B_dist_x(i)*er_B_dist_x(i) 
    + er_B_dist_y(i)*er_B_dist_y(i) 
    + er_B_dist_z(i)*er_B_dist_z(i));
// ------------------------------------------- //
er_C_dist_x(i) = er_C_X - spkX(i);
er_C_dist_y(i) = er_C_Y - spkY(i);
er_C_dist_z(i) = er_C_Z - spkZ(i);
er_C_dist(i) = sqrt(er_C_dist_x(i)*er_C_dist_x(i) 
    + er_C_dist_y(i)*er_C_dist_y(i) 
    + er_C_dist_z(i)*er_C_dist_z(i));
// ------------------------------------------- //
er_D_dist_x(i) = er_D_X - spkX(i);
er_D_dist_y(i) = er_D_Y - spkY(i);
er_D_dist_z(i) = er_D_Z - spkZ(i);
er_D_dist(i) = sqrt(er_D_dist_x(i)*er_D_dist_x(i) 
    + er_D_dist_y(i)*er_D_dist_y(i) 
    + er_D_dist_z(i)*er_D_dist_z(i));
// ------------------------------------------- //
er_E_dist_x(i) = er_E_X - spkX(i);
er_E_dist_y(i) = er_E_Y - spkY(i);
er_E_dist_z(i) = er_E_Z - spkZ(i);
er_E_dist(i) = sqrt(er_E_dist_x(i)*er_E_dist_x(i) 
    + er_E_dist_y(i)*er_E_dist_y(i) 
    + er_E_dist_z(i)*er_E_dist_z(i));
// ------------------------------------------- //
er_F_dist_x(i) = er_F_X - spkX(i);
er_F_dist_y(i) = er_F_Y - spkY(i);
er_F_dist_z(i) = er_F_Z - spkZ(i);
er_F_dist(i) = sqrt(er_F_dist_x(i)*er_F_dist_x(i) 
    + er_F_dist_y(i)*er_F_dist_y(i) 
    + er_F_dist_z(i)*er_F_dist_z(i));
// ------------------------------------------- //
// ------ N. B. ------- //
// A = parete frontale
// B = parete destra
// C = parete posteriore
// D = parete sinistra
// E = soffitto (piano)
// F = pavimento
// -------------------- //

// delay ER in campioni
delay_er_A_sec(i) = er_A_dist(i) / c;
delay_er_A_smpls(i) = delay_er_A_sec(i) * ma.SR;
delay_er_B_sec(i) = er_B_dist(i) / c;
delay_er_B_smpls(i) = delay_er_B_sec(i) * ma.SR;
delay_er_C_sec(i) = er_C_dist(i) / c;
delay_er_C_smpls(i) = delay_er_C_sec(i) * ma.SR;
delay_er_D_sec(i) = er_D_dist(i) / c;
delay_er_D_smpls(i) = delay_er_D_sec(i) * ma.SR;
delay_er_E_sec(i) = er_E_dist(i) / c;
delay_er_E_smpls(i) = delay_er_E_sec(i) * ma.SR;
delay_er_F_sec(i) = er_F_dist(i) / c;
delay_er_F_smpls(i) = delay_er_F_sec(i) * ma.SR;

// ----------- attenuazione distanza ER (gain = k/d) ----------- //
// dove k = (1 - alpha), con alpha: coefficiente di assorbimento //
alpha = vgroup("[3]Mix", 
    hgroup("[1]Reflections Settings", 
        hslider("[1]Attenuation Coefficient",0.67,0,1,0.01)))
            : si.smoo;
k = sqrt(1 - alpha);
er_A_gain(i) = k / max(er_A_dist(i),0.001);
er_B_gain(i) = k / max(er_B_dist(i),0.001);
er_C_gain(i) = k / max(er_C_dist(i),0.001);
er_D_gain(i) = k / max(er_D_dist(i),0.001);
er_E_gain(i) = k / max(er_E_dist(i),0.001);
er_F_gain(i) = (k / max(er_F_dist(i),0.001)) * er_floorgain
with{
    er_floorgain = vgroup(
        "[3]Mix",  hgroup(
        "[1]Reflections Settings",vslider("[2]Floor Attenuation[unit:dB][style:knob]",0,-24,0,0.1)))
            : ba.db2linear
            : si.smoo;
};

// buffer delay = frequenza di campionamento / 10

// fractional delay lines per ER
delay_er_A_int(i) = int(delay_er_A_smpls(i));
delay_er_A_frac(i) = delay_er_A_smpls(i) - delay_er_A_int(i);
delay_er_B_int(i) = int(delay_er_B_smpls(i));
delay_er_B_frac(i) = delay_er_B_smpls(i) - delay_er_B_int(i);
delay_er_C_int(i) = int(delay_er_C_smpls(i));
delay_er_C_frac(i) = delay_er_C_smpls(i) - delay_er_C_int(i);
delay_er_D_int(i) = int(delay_er_D_smpls(i));
delay_er_D_frac(i) = delay_er_D_smpls(i) - delay_er_D_int(i);
delay_er_E_int(i) = int(delay_er_E_smpls(i));
delay_er_E_frac(i) = delay_er_E_smpls(i) - delay_er_E_int(i);
delay_er_F_int(i) = int(delay_er_F_smpls(i));
delay_er_F_frac(i) = delay_er_F_smpls(i) - delay_er_F_int(i);

// --------------------------------------------- //
// --------- INTERPOLAZIONE LAGRANGE ----------- //
// - Lagrange ordine 3  (interpola 4 campioni) - //
//
// N.B.: proteggere: de.delay(max_delay, min(max_delay-2, delay_int(i)+2));
//
er_A_lagrangeFDL(i) =
    interp_A, er_A_yCoords
    : it.lagrangeInterpolation(N,xCoordsList)
with{
    mu_I = delay_er_A_frac(i);
    interp_A = 1 + mu_I;
    er_A_yCoords = _ <: 
        de.delay(max_delay, safe_delay_index(delay_er_A_int(i) - 1)),
        de.delay(max_delay, safe_delay_index(delay_er_A_int(i))),
        de.delay(max_delay, safe_delay_index(delay_er_A_int(i) + 1)),
        de.delay(max_delay, safe_delay_index(delay_er_A_int(i) + 2));
};
er_B_lagrangeFDL(i) =
    interp_B, er_B_yCoords
    : it.lagrangeInterpolation(N,xCoordsList)
with{
    mu_II = delay_er_B_frac(i);
    interp_B = 1 + mu_II;
    er_B_yCoords = _ <: 
        de.delay(max_delay, safe_delay_index(delay_er_B_int(i) - 1)),
        de.delay(max_delay, safe_delay_index(delay_er_B_int(i))),
        de.delay(max_delay, safe_delay_index(delay_er_B_int(i) + 1)),
        de.delay(max_delay, safe_delay_index(delay_er_B_int(i) + 2));
};
er_C_lagrangeFDL(i) =
    interp_C, er_C_yCoords
    : it.lagrangeInterpolation(N,xCoordsList)
with{
    mu_III = delay_er_C_frac(i);
    interp_C = 1 + mu_III;
    er_C_yCoords = _ <: 
        de.delay(max_delay, safe_delay_index(delay_er_C_int(i) - 1)),
        de.delay(max_delay, safe_delay_index(delay_er_C_int(i))),
        de.delay(max_delay, safe_delay_index(delay_er_C_int(i) + 1)),
        de.delay(max_delay, safe_delay_index(delay_er_C_int(i) + 2));
};
er_D_lagrangeFDL(i) =
    interp_D, er_D_yCoords
    : it.lagrangeInterpolation(N,xCoordsList)
with{
    mu_IV = delay_er_D_frac(i);
    interp_D = 1 + mu_IV;
    er_D_yCoords = _ <: 
        de.delay(max_delay, safe_delay_index(delay_er_D_int(i) - 1)),
        de.delay(max_delay, safe_delay_index(delay_er_D_int(i))),
        de.delay(max_delay, safe_delay_index(delay_er_D_int(i) + 1)),
        de.delay(max_delay, safe_delay_index(delay_er_D_int(i) + 2));
};
er_E_lagrangeFDL(i) =
    interp_E, er_E_yCoords
    : it.lagrangeInterpolation(N,xCoordsList)
with{
    mu_V = delay_er_E_frac(i);
    interp_E = 1 + mu_V;
    er_E_yCoords = _ <: 
        de.delay(max_delay, safe_delay_index(delay_er_E_int(i) - 1)),
        de.delay(max_delay, safe_delay_index(delay_er_E_int(i))),
        de.delay(max_delay, safe_delay_index(delay_er_E_int(i) + 1)),
        de.delay(max_delay, safe_delay_index(delay_er_E_int(i) + 2));
};
er_F_lagrangeFDL(i) =
    interp_F, er_F_yCoords
    : it.lagrangeInterpolation(N,xCoordsList)
with{
    mu_VI = delay_er_F_frac(i);
    interp_F = 1 + mu_VI;
    er_F_yCoords = _ <: 
        de.delay(max_delay, safe_delay_index(delay_er_F_int(i) - 1)),
        de.delay(max_delay, safe_delay_index(delay_er_F_int(i))),
        de.delay(max_delay, safe_delay_index(delay_er_F_int(i) + 1)),
        de.delay(max_delay, safe_delay_index(delay_er_F_int(i) + 2));
};

// ----------- INTERPOLAZIONE HERMITE CUBICA ----------- //
// -- cubicHermite(y0, y1, y2, y3, mu) definita sopra -- //
er_A_hermiteFDL(i) = cubicHermite(
    de.delay(max_delay, safe_delay_index(delay_er_A_int(i) - 1)),
    de.delay(max_delay, safe_delay_index(delay_er_A_int(i))),
    de.delay(max_delay, safe_delay_index(delay_er_A_int(i) + 1)),
    de.delay(max_delay, safe_delay_index(delay_er_A_int(i) + 2)),
    delay_er_A_frac(i)
);
er_B_hermiteFDL(i) = cubicHermite(
    de.delay(max_delay, safe_delay_index(delay_er_B_int(i) - 1)),
    de.delay(max_delay, safe_delay_index(delay_er_B_int(i))),
    de.delay(max_delay, safe_delay_index(delay_er_B_int(i) + 1)),
    de.delay(max_delay, safe_delay_index(delay_er_B_int(i) + 2)),
    delay_er_B_frac(i)
);
er_C_hermiteFDL(i) = cubicHermite(
    de.delay(max_delay, safe_delay_index(delay_er_C_int(i) - 1)),
    de.delay(max_delay, safe_delay_index(delay_er_C_int(i))),
    de.delay(max_delay, safe_delay_index(delay_er_C_int(i) + 1)),
    de.delay(max_delay, safe_delay_index(delay_er_C_int(i) + 2)),
    delay_er_C_frac(i)
);
er_D_hermiteFDL(i) = cubicHermite(
    de.delay(max_delay, safe_delay_index(delay_er_D_int(i) - 1)),
    de.delay(max_delay, safe_delay_index(delay_er_D_int(i))),
    de.delay(max_delay, safe_delay_index(delay_er_D_int(i) + 1)),
    de.delay(max_delay, safe_delay_index(delay_er_D_int(i) + 2)),
    delay_er_D_frac(i)
);
er_E_hermiteFDL(i) = cubicHermite(
    de.delay(max_delay, safe_delay_index(delay_er_E_int(i) - 1)),
    de.delay(max_delay, safe_delay_index(delay_er_E_int(i))),
    de.delay(max_delay, safe_delay_index(delay_er_E_int(i) + 1)),
    de.delay(max_delay, safe_delay_index(delay_er_E_int(i) + 2)),
    delay_er_E_frac(i)
);
er_F_hermiteFDL(i) = cubicHermite(
    de.delay(max_delay, safe_delay_index(delay_er_F_int(i) - 1)),
    de.delay(max_delay, safe_delay_index(delay_er_F_int(i))),
    de.delay(max_delay, safe_delay_index(delay_er_F_int(i) + 1)),
    de.delay(max_delay, safe_delay_index(delay_er_F_int(i) + 2)),
    delay_er_F_frac(i)
);
// --------------------------------------------------------------------- //
interpolatedFDL_erA(i) = 
    select2(interp_mode, 
            er_A_lagrangeFDL(i),
            er_A_hermiteFDL(i)
    );
interpolatedFDL_erB(i) =
    select2(interp_mode, 
            er_B_lagrangeFDL(i),
            er_B_hermiteFDL(i)
    );
interpolatedFDL_erC(i) =
    select2(interp_mode, 
            er_C_lagrangeFDL(i),
            er_C_hermiteFDL(i)
    );
interpolatedFDL_erD(i) =
    select2(interp_mode, 
            er_D_lagrangeFDL(i),
            er_D_hermiteFDL(i)
    );
interpolatedFDL_erE(i) =
    select2(interp_mode, 
            er_E_lagrangeFDL(i),
            er_E_hermiteFDL(i)
    );
interpolatedFDL_erF(i) =
    select2(interp_mode, 
            er_F_lagrangeFDL(i),
            er_F_hermiteFDL(i)
    );

// percorso suono riflesso (ordine 1)
er_A_Path(i) =
    interpolatedFDL_erA(i)
    : *(er_A_gain(i));
er_B_Path(i) =
    interpolatedFDL_erB(i)
    : *(er_B_gain(i));
er_C_Path(i) =
    interpolatedFDL_erC(i)
    : *(er_C_gain(i));
er_D_Path(i) =
    interpolatedFDL_erD(i)
    : *(er_D_gain(i));
er_E_Path(i) =
    interpolatedFDL_erE(i)
    : *(er_E_gain(i));
er_F_Path(i) =
    interpolatedFDL_erF(i)
    : *(er_F_gain(i));


// --------------------------------------------------------------------- //
// riflessioni del secondo ordine (Late Reflections - LR) - rete di APF  //
// ------------------- PROVVISORIO: DA RIFARE MEGLIO ------------------- //
// --------------------------------------------------------------------- //
lr_offset_ms = vgroup("[3]Mix",
    hgroup("[1]Reflections Settings", 
        hgroup("[4]Late Reflections", 
            hslider("[1]LR Time Offset[unit:ms][style:knob]", 0, 0, 40, 0.1)))) 
    : si.smoo;

lr_decay = vgroup("[3]Mix", 
    hgroup("[1]Reflections Settings", 
        hgroup("[4]Late Reflections", 
            hslider("[3]LR Decay[style:knob]", 0.1, 0, 1, 0.01))))
    : si.smoo;

lr_size = vgroup("[3]Mix", 
    hgroup("[1]Reflections Settings", 
        hgroup("[4]Late Reflections", 
            hslider("[2]LR Size[style:knob]", 0.1, 0, 1, 0.01))))
    : si.smoo;

lr_gain = vgroup("[3]Mix", 
    hgroup("[1]Reflections Settings", 
        hgroup("[4]Late Reflections", 
            hslider("[4]LR Gain[unit:dB][style:knob]", -6, -18, 18, 0.01))))
    : ba.db2linear : si.smoo;

lr_offset_smpls_float = (lr_offset_ms / 1000) * ma.SR;
lr_offset_smpls = min(lr_offset_smpls_float, max_delay - 1);

apf1_del(i) = int(ma.SR * (0.03 + 0.02 * lr_size) + i * 7);
apf2_del(i) = int(ma.SR * (0.04 + 0.03 * lr_size) + i * 11);
apf3_del(i) = int(ma.SR * (0.05 + 0.04 * lr_size) + i * 13);
apf4_del(i) = int(ma.SR * (0.06 + 0.05 * lr_size) + i * 17);

fb1 = 0.65 * lr_decay;
fb2 = 0.58 * lr_decay;
fb3 = 0.49 * lr_decay;
fb4 = 0.34 * lr_decay;

lr_processor(er_delay_smpls, i) = 
    _ : delay_interpolated : allpass_chain
with {
    total_delay = er_delay_smpls + lr_offset_smpls;
    delay_int = int(total_delay);
    delay_frac = total_delay - delay_int;

    lagrange_fdl(x) = (interp_X, yCoords : it.lagrangeInterpolation(N, xCoordsList))
    with {
        mu = delay_frac;
        interp_X = 1 + mu;
        yCoords = x <: 
            de.delay(max_delay, safe_delay_index(delay_int - 1)),
            de.delay(max_delay, safe_delay_index(delay_int)),
            de.delay(max_delay, safe_delay_index(delay_int + 1)),
            de.delay(max_delay, safe_delay_index(delay_int + 2));
    };

    hermite_fdl(x) = cubicHermite(
        de.delay(max_delay, safe_delay_index(delay_int - 1)),
        de.delay(max_delay, safe_delay_index(delay_int)),
        de.delay(max_delay, safe_delay_index(delay_int + 1)),
        de.delay(max_delay, safe_delay_index(delay_int + 2)),
        delay_frac
    );

    delay_interpolated = _ <: (lagrange_fdl, hermite_fdl) : select2(interp_mode);

    // Catena di all-pass
    allpass_chain = 
        fi.allpass_comb(max_delay, apf1_del(i), fb1)
        : fi.allpass_comb(max_delay, apf2_del(i), fb2)
        : fi.allpass_comb(max_delay, apf3_del(i), fb3)
        : fi.allpass_comb(max_delay, apf4_del(i), fb4)
        : *(0.125)
        : *(lr_gain);
};

lr_A(i) = lr_processor(delay_er_A_smpls(i), i) * er_A_gain(i);
lr_B(i) = lr_processor(delay_er_B_smpls(i), i) * er_B_gain(i);
lr_C(i) = lr_processor(delay_er_C_smpls(i), i) * er_C_gain(i);
lr_D(i) = lr_processor(delay_er_D_smpls(i), i) * er_D_gain(i);
lr_E(i) = lr_processor(delay_er_E_smpls(i), i) * er_E_gain(i);
lr_F(i) = lr_processor(delay_er_F_smpls(i), i) * er_F_gain(i);

// somma seconde riflessioni
LR_mix(i) = 
    (lr_A(i) 
    + lr_B(i)
    + lr_C(i)
    + lr_D(i)
    + lr_E(i)
    + lr_F(i));
// --------------------------------------------------------------------- //
// --------------------------------------------------------------------- //
// --------------------------------------------------------------------- //

// somma prime riflessioni
ER_mix(i) =
    (er_A_Path(i)
    + er_B_Path(i)
    + er_C_Path(i)
    + er_D_Path(i)
    + er_E_Path(i)
    + er_F_Path(i));

// somma suono diretto + prime riflessioni + late reflections
outGain = vgroup("[3]Mix", 
    hslider("[4]Output Gain[unit:dB]",0,-18,12,0.01))
          : ba.db2linear : si.smoo;

sel1 = 1 - 
    vgroup("[3]Mix",
        hgroup("[1]Reflections Settings",  
            hgroup("[3]Reflections Mute", 
                (checkbox("[1]ER Mute")))));
sel2 = 1 -
    vgroup("[3]Mix",
        hgroup("[1]Reflections Settings", 
            hgroup("[3]Reflections Mute",  
                (checkbox("[2]LR Mute")))));

// ------------------------------------------------------------------------- //
// -------------- Mute in caso di configurazione impossibile --------------- //
// ------------------------------------------------------------------------- //
dist2 = (srcX_sel*srcX_sel + srcY_sel*srcY_sel);
valid_src_check1 = 
    dist2 > (radius_raw*radius_raw); //                                          = 1 se sorgente esterna alla circonferenza

// valid_radius_check = radius_raw < (min(roomX/2, roomY/2) - 0.1); 
// incompleta, meglio:
valid_radius_check = radius_raw <= radius_max;                     //            = 1 se i diffusori sono all'interno della stanza
                                                                   //                e almeno a 10cm dalla parete più vicina
valid_src_check2 =  
    (abs(srcX_sel) <= roomX/2) *                                   //            = 1 se la sorgente si trova all'interno
    (abs(srcY_sel) <= roomY/2) *                                   //              della stanza
    (srcZ_cart <= roomZ) * (srcZ_cart >= 0);

// ------------------------------------------------------------------------- //
// moltiplicatore globale "valid_state":                                     //
// valid_state = 1 ---> configurazione valida                                //
// valid_state = 0 ---> configurazione impossibile                           //
// valid_state = 0 se almeno una di queste condizioni viene soddisfatta:     //
//      - sorgente non esterna alla circonferenza di raggio radius;          //
//      - radius > min(roomX/2, roomY/2);                                    //
//      - la sorgente si trova fuori dalla stanza.                           //
valid_state = valid_src_check1 * valid_radius_check * valid_src_check2       //
              : si.smoo;                                              //
// ------------------------------------------------------------------------- //

// ----------------------- SWITCH per "valid_state" ------------------------ //
valid_state_disable = 
    hgroup("[4]Misc", 
        checkbox(
            "[2]Disable Auto-mute (Allow Impossible Configurations)")
    );

// -------- MIX FINALE no automute -------- //
dP_ER_LR(i) =
    ((directPath(i)
    + (ER_mix(i) * sel1)
    + (LR_mix(i) * sel2))
    * outGain);
// --------- MIX FINALE automute ---------- //
dP_ER_LR_autoMUTE(i) =
    ((directPath(i)
    + (ER_mix(i) * sel1)
    + (LR_mix(i) * sel2))
    * outGain
    * valid_state);
// ---------------------------------------- //
sig(i) = select2(
    valid_state_disable,
    dP_ER_LR_autoMUTE(i),
    dP_ER_LR(i));

// ROUTING: (ch:1,2,3,4,5,6,7,8) = 
// (davanti sx, davanti dx, laterale anteriore sx,laterale anteriore dx, 
// laterale posteriore sx, laterale posteriore dx, dietro sx, dietro dx).
// ------------------------------- SOLUZIONE 1: ------------------------------- //
// router = route(8, 8, (1,2), (2,4), (3,6), (4,8), (5,7), (6,5), (7,3), (8,1));
// ------------------------------- SOLUZIONE 2: ------------------------------- //
out = 
    sig(7),
    sig(0),
    sig(6),
    sig(1),
    sig(5),
    sig(2),
    sig(4),
    sig(3);

// process
process = _ <: out;

/* ==========================================================================================
===================================== MIGLIORIE DA FARE =====================================
========================================= SULLE LR ==========================================
LR: source → wall A → wall B → listener
Non: source → wall → listener + offset
-----------------------------------------------------
LR: campo diffuso globale
Non: indipendenti per diffusore
-----------------------------------------------------
realizzare LR con Schroeder o FDN
sostituire reti di APF in serie
-----------------------------------------------------
ritardi dei filtri: primi o comunque incommensurabili
ritardi e fb indipendenti da i
limitare i fb per filtri in cascata
-----------------------------------------------------
rete non solo diffusiva: integrare fb globale
-----------------------------------------------------
=============================================================================================
=================================== COSTO COMPUTAZIONALE ====================================
Ora: 224 buffer separati per i delay 
    --> (computazionalmente costoso)
Ottimizzazione (se fattibile): 
    usare un singolo delay buffer globale 
    e fare solo letture multiple
=============================================================================================
=============================================================================================
========================================================================================== *
/* ==========================================================================================
=================== PROMEMORIA MIGLIORAMENTI (DA FARE) secondo DeepSeek =====================
=============================================================================================

1.  Auto‑mute: la condizione valid_src_check1 verifica se la sorgente è FUORI dal cerchio
    (dist2 > radius_raw^2), ma dovrebbe essere DENTRO la stanza e NON oltre il raggio? 
    Attualmente esclude molte posizioni realistiche (es. sorgente tra centro e diffusori).
    Rivedere la logica.

2.  Ritardi molto piccoli (delay_int = 0): safe_delay_index forza l’indice a 1, ma per 
    l’interpolazione servirebbero i campioni -1,0,1,2. Si leggono invece 1,1,2,3 causando 
    errori. Soluzioni: estendere buffer di qualche campione e permettere accesso a indice 0; 
    oppure introdurre un offset minimo di 1 campione su tutti i ritardi (compensando gain).

3.  Modello fisico delle riflessioni: il ritardo e il gain sono calcolati rispetto al diffusore,
    non all’ascoltatore (che è al centro). Per una fisica più accurata servirebbe la distanza
    dall’immagine all’ascoltatore. Valutare se l’effetto artistico attuale è accettabile o va 
    modificato.

4.  Ridondanza nei calcoli delle distanze per le 6 riflessioni: definire funzioni parametriche
    (imageX(parete), imageY(parete), imageZ(parete)) e una distanza(i, parete) per ridurre il 
    codice e gli errori di copia/incolla.

5.  center_Z (altezza orecchie) è definito ma mai utilizzato. Se serve modellare un ascoltatore
    con altezza diversa dai diffusori, va integrato nei calcoli di distanza e riflessioni.

6.  Potenziale instabilità delle reti all‑pass in serie (LR): i coefficienti di feedback sono
    moderati, ma ritardi commensurabili potrebbero causare picchi di guadagno. Finché non si
    passa a FDN, limitare ulteriormente i coefficienti o aggiungere un guadagno di sicurezza.

7.  Ad alte frequenze di campionamento (es. 192 kHz) i ritardi degli all‑pass (es. 0.03 s)
    possono superare max_delay (0.28 s). Aggiungere un clamp simile a safe_delay_index anche
    per i ritardi della sezione LR.

8.  Routing dei canali fisso: se si volesse maggiore flessibilità, definire una tabella di 
    riordino parametrica (non prioritario).

9.  Bilanciamento diretto/riflessi: mancano controlli separati per il livello del suono diretto
    rispetto alle riflessioni (oltre al gain finale).

10. Documentare le convenzioni adottate: modello con ascoltatore al centro del cerchio,
    riflessioni calcolate rispetto ai diffusori (non all’ascoltatore) – chiarire nei commenti
    per evitare fraintendimenti sull’accuratezza fisica.

   ========================================================================================== */