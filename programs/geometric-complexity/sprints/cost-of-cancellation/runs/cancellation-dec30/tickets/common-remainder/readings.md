# Many dispersed binary readings using linearly many maxima

**Counting lemma.** Write $h=s^2$. For every polynomially bounded list length $r$ and all sufficiently large $s$ there are $r$ binary readings of an $h$-bit vector with the following property. For any integer $`h^{1/2}\le q\le\min(h,r)`$, prescribing arbitrary values at any $q$ positions leaves at most

```math
                          2^{h-3q/4}                                  \qquad (7)
```

possible input vectors. Moreover all these readings on separated matrix signs admit a **single** circuit of $O(h+r)$ physical binary maxima with arbitrary linear forms and reuse. No table or observation is given to the choice of readings. The construction is by existence and all claims concern size.

## The count

Set $k=\lceil\log_2(2h)\rceil$. Group the output positions in blocks of $k$, discarding unused final positions. For each block independently choose integer coefficients $a_e$ independently and uniformly in $[0,2^k-1]$. Take the low $k$ binary digits of

```math
                       \sum_{e=1}^h a_e x_e,\qquad x\in\{0,1\}^h .    \qquad (8)
```

For a fixed ordered tuple of $t=\lfloor h/4\rfloor$ inputs linearly independent over the two-element field, all $tr$ displayed bits are jointly uniform. Indeed the matrix of the tuple has a minor of size $t$ of odd determinant. In each block, fixing the coefficients outside this minor leaves a bijection from the remaining coefficients modulo $2^k$ to the tuple of residues, by the determinant identity. Blocks are independent. This elementary uniformity is used solely to count the finite label classes.

At specified positions and bits as above the expected number of ordered independent tuples satisfying them is at most $`2^{t(h-q)}`$. If (7) fails there are at least $`2^{t(h-3q/4-1)}`$ such tuples. Choose one input at a time, since the earlier span excludes at most $`2^{t-1}\le2^{h-3q/4-1}`$ options at any step. Thus the chance of failure for this prescription is at most $`2^{-t(q/4-1)}`$. Summing $(2r)^q$ times that probability over the indicated $q$ gives less than one for large $s$. This proves existence simultaneously. The constants in the proof also work for any single prescribed linear-sized $q$.

## Realization on a fractional matrix

On the separated matrices used below each $X_e$ differs from $1+(\delta/2)\sigma_e$ by at most $`2^{-20}\delta`$, with $\sigma_e=\pm1$. Compute

```math
          x_e=\mathrm{clip}\left(1/2+2(X_e-1)/\delta\right),\qquad\space
          \mathrm{clip}(u)=\max(0,u)-\max(0,u-1).
```

This recovers the positive signs and gives values in $[0,1]$ at every price. The sum (8) is between zero and $`2^{2k}-1`$. For each block of outputs use $2k$ high-to-low trials. Starting at prefix zero, at bit $i$ form the candidate by adding $2^i$ to the old prefix. Clip the raw sum minus this candidate plus one, then add $2^i$ times the clipped output to the old prefix. For integer inputs these operations read the exact binary expansion by induction, including equality at a candidate. On noninteger inputs this is just a continuous test. Its values need no interpretation as bits there.

This uses $2h+4k\lceil r/k\rceil$ maxima. It is important to **keep all the low digits** in each block. Charging a full binary expansion for each requested bit would lose the counting scale. The price scale is the selector single coefficient divided by the penalty. Use it for every constant to give homogeneous gates. The circuit only reads weights and scale.

## Consequence for a label class

Use entropies in bits. Suppose that for a law on signs at least $q$ of these readings have minority probability less than $1/32$. The tuple of any $q$ such readings has entropy at most $q H_2(1/32)\lt q/4$ by subadditivity, where $H_2$ is binary entropy. Conditional on this tuple there are at most the number (7) of inputs. Thus the sign entropy is at most $h-q/2$. This works for **every** distribution on the sign cube, including nonuniform laws from conditioning on external data. It controls the number of biased readings for that whole class. Individual readings need not be pairwise independent under the conditioned law.
