declare name "matrix";

// creates a matrix line of row number r with c columns
matrix(R,C) = par(r, R, line(r,C)) :> par(c, C, _)
with {
    nodo(r,c) = *(checkbox("vmatrix/n%2r/%2c")); // change organization here
    line(r, C) = _ <: par(c, C, nodo(r,c));
};

process = matrix(4,3);