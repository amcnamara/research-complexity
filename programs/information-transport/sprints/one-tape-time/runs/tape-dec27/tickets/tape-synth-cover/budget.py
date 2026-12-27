"""Exact integer checks for (6), (7) and the shared/private interpolation.

Only the bit lengths of the integers can be large. No function, circuit,
cost class or dictionary of the asymptotic construction is enumerated.
"""
from math import isqrt


def ceildiv(a, b):
    return (a + b - 1) // b


def check(h, num, den):
    # s = 2^h, delta = num/den. Factors of 2^h cancel in most checks.
    ell = h.bit_length()
    assert 0 < num <= den
    j = 6 * (isqrt((h*ell*den - 1)//num) + 1)
    b = 2 * ceildiv(h+j, 2)
    d = h - 30*ell
    assert b > h > d > 0
    scale = 1 << (3*ell)  # s/R
    g0 = ceildiv(num * scale * (h + ell), den*b)
    common = 2 * ((den-num) * scale * (h+ell) // (2*den))
    choices = [g0]
    if (g0*b//2) % 2:
        choices.append(g0+1)
    counts = 0
    for g in choices:
        if num != den and (g*b//2) % 2:
            continue
        cols = common + g*b//2
        assert h-3*ell+(cols-1).bit_length()+1 < 16*h
        # Normalize all material amounts per row. bound the loss on rounding T up
        # by 1/R <= 1/scale since R >= scale for these samples.
        assert h >= 6*ell
        tr = ceildiv(40 * scale**2 * ell, j) + 1  # upper for scale*T/R
        assert tr < scale*g
        tot = common+g*b
        assert scale*(h+ell)-2 <= tot <= scale*(h+ell)+2*b
        # Whole gates per row, with a conservative allowance for ordinary
        # pieces, all pairs of blocks, column and row tests, affine map and masks.
        raw = 32*(common+g*b)**2*b**3
        library = ceildiv(raw, 1 << (27*ell))  # 2^d/R
        row = 4*h
        # One gate per row dominates all small address work. For m=sqrt(s)
        # and m=16h, m <= 2^(h/2), so it suffices that R/m >= 128 h^3.
        assert h//2-3*ell >= (128*h**3).bit_length()
        assert (32*tot*h).bit_length() <= h-3*ell
        overhead = library + row + 6
        # Use the lower bound 40*s*ell/J on T to establish savings.
        assert j*(tot+d*overhead) <= j*d*scale + 40*scale*ell*(b-d)
        assert h*(tot+d*overhead) <= (h+40*ell)*d*scale
        assert h*(tot+2*d*overhead) <= (h+40*ell)*d*scale
        assert (2*den*h*(common+g*b//2+d*overhead)
                <= ((2*den-num)*h+80*ell*den)*d*scale)
        # Scaled losses in (5) and (11), lower bounds as fractions of delta*L.
        direct = (g*b*scale - 2*g*scale*(b-d+3+2*b.bit_length()) - 2*tr*b)
        spectral = (g*b*scale - 4*g*scale*(b-d+7) - 2*tr*b)
        assert min(direct, spectral) > 0
        if num*h >= 10**6*ell*den:
            assert b*100 <= 101*h
            assert 3*den*spectral > 2*num*h*scale**2
            assert (2*den-num)*h+80*ell*den < 2*den*h
        # These exponents precede the density and local-response losses.
        print("h", h, "delta", (num, den), "rounded blocks", g-g0,
              "direct exponent / (delta L)", round(den*direct/(2*num*h*scale**2), 5),
              "spectral exponent / (delta L)", round(den*spectral/(4*num*h*scale**2), 5))
        counts += 1
    assert counts
    return counts


if __name__ == "__main__":
    cases = 0
    for h in (2**16, 2**18, 2**20, 2**25, 2**30, 2**40):
        cases += check(h, 1, 1)
        if h >= 10**6*h.bit_length():
            for a, b in ((1, 2), (10**6*h.bit_length(), h)):
                cases += check(h, a, b)
    print("Parameter checks", cases, "covering two schedules each")
