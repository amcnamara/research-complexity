# One middle interval controls all intervals

Working comparison for [Fathi’s middle-layer question, p. 240](https://zenodo.org/records/25582128). Compare Theorem 82 on prescribed ranks. The argument below uses direct padding and the shared inverter, without a supplied decrease-count circuit. Hand argument, finite controls only, independent review and priority open. See the [source map](README.md) for the fixed-width argument of Kardeş, §5, and Fischer's simultaneous inverter.

## Translation

Suppose that for each fixed input size exponent $A$ there is **one** exponent $B$ as follows. At length $4n$, every monotone function with an unrestricted circuit of size at most $(4n)^A$ has a monotone circuit of size at most $(4n)^B$ agreeing with it on the $D=D(4n)$ layers starting at weight $2n$, where $1\le D\le n$. No requirement outside the interval is necessary.

Take an $n$-bit monotone function $f$ of size at most $n^A$. The function ignoring $3n$ extra bits still qualifies. Use **one** middle-interval circuit as a template. For a block $[a,b]$ of at most $D$ consecutive weights in $[1,n]$, tie exactly $2n-a$ of the extra inputs high and the rest low. This is legal since $n\le 2n-a\lt 2n$. The resulting circuit $H_a$ is correct on that block. Outside it we can use the positive mask $T_a=[\lvert x\rvert\ge a]$ and the complement of $T_{b+1}$. In particular an interval promise and a monotone extension zero below, one above, differ by only two ordinary thresholds, via $(H_a\land T_a)\lor T_{b+1}$.

Partition $[1,n]$ into $K=\lceil n/D\rceil$ consecutive blocks. If $f(0)=1$ return one. Otherwise compute

```math
\bigvee_{[a,b]} (H_a\land T_a\land\neg T_{b+1}).
```

The last upper mask is the constant one. Thresholds have polynomial monotone size by dynamic programming. Fischer inverts the remaining $K-1$ wires jointly with at most $\lceil\log_2 K\rceil$ NOT gates, including zero when $K=1$. Make $K$ copies of the **same** template with different constants. Total size stays polynomial. Thus $D\to\infty$ would give an unbounded additive saving. For functions from a subclass, the hypothesis must cover their ignored-variable extensions. Existence of a suitable circuit at each length gives no uniform construction.

## A conditional ceiling

Assume a monotone family on $3r$ bits with unrestricted size polynomial in $r$ and monotone size at least $2^{cr}$ for all sufficiently large $r$, for some $c\gt 0$. The selected degree-three matching hosts used in [HalfCliqueMatching](README.md#follow-up-screen) are the intended external input. A matching algorithm with the host hardwired suffices for the unrestricted side.

Let $r=\lfloor(D-1)/3\rfloor$. Ignore all other bits, then tie exactly $2n$ of them high. This is possible since $3r\le n$. Every assignment to the $3r$ free inputs lands inside the middle interval. A successful simulator therefore has size at least $2^{cr}$ by monotone restriction. **Any universal polynomial-size guarantee forces $D=O(\log n)$** under that premise, even on a subsequence where $D/\log n$ is unbounded. An existence result for just a particular family or inputs invariant under permutations needs its own argument.

This leaves the range of growing widths up to logarithmic. A small circuit for a *different* extension on each layer does not suffice unless their union can be implemented monotonically. The upper masks in the translation cost inversions. The open step is eliminating them *within* a growing block.

## Falsification

Run `python3 metrics/2026-12-25-circuits/central_bands.py`. It checks all monotone truth tables through four variables, including constants, shortened final blocks and arbitrary adversarial answers outside each promised interval. It checks the count of inverter inputs, not Fischer's gate construction or the external lower bound.
