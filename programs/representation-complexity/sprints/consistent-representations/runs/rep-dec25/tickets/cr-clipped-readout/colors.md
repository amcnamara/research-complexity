# How much ambiguity can the endpoint remove?

RANK · `cr-clipped-readout` · 26 December 2026 UTC · candidate hand proof

## The size of a separate message

Use the [actual labels and endpoints](cuts.md#the-prescribed-table), put $`Q=1/h`$, $`d=T+1`$, and write $`M_i`$ for the number of possible messages at slot $i$ when a deterministic function of its own label is sent to an unrestricted decoder. The following bounds locate a limitation of [the list condition](recovery.md). All constants may depend on the fixed slot count.

* For a TV gap at least $`0.10`$, on **each** set $I$ of $`m\gt4`$ nonadjacent internal slots,

```math
                \left(\prod_{i\in I} M_i\right)^{1/m}
                     \ge c_m Q^{10-40/m}.
                     \qquad (1)
```

* There is a fixed coloring at each slot with at most

```math
            M=\left\lceil Q^{10-4/d}(\log Q)^{3d+5}\right\rceil
                     \qquad (2)
```

  colors. **One nonnegative chronological scalar** on these messages with full sup at most $`\lceil\log Q\rceil^d`$ has second moments at most $`1+o(1)`$ at $y$ and $`o(1)`$ at $x$, with clipped-square gap $`1-o(1)`$. Its allowed width in this construction is $`O_d(Q^4)`$. This is exponential in $b$ and is the resource relaxed in this control.

For example the lower bound applies to the $`T/2`$ odd slots. Thus for the common message budget the deficit from exponent ten has order $`1/T`$ in these two bounds, with different constants. The limits here always take $N$ large at fixed $T$. By the Haar ball bound in [recovery](recovery.md#consequences-for-product-representations), the success probability of a radius-$`C h`$ list of length $`Q^{o(1)}`$ from an individual color in (2) is at most

```math
                  O_C(M Q^{o(1)} h^{10})=o(1).
```

Thus one cannot require each slot to determine its own rotation at the separation scale with a subpower list just from distinguishing the laws. Individual ambiguity can persist even at every slot. Joint information and chronological bond width are separate charges.

## Direct bound averaged over messages

Use [the posterior matrix comparison](recovery.md#two-harmonic-estimates), now averaged over the original messages. If a message has prior probability $p$, its posterior density is bounded by $`1/p`$ with respect to Haar. For two independent rotations from this posterior the probability that their distance is at most $s$ is bounded by $`\min(1,C s^{10}/p)`$. Integrating the tail of the reciprocal distance gives mean at most $`C' p^{-1/10}`$ (split the integral at $`p^{-1/10}`$). By the character bound and concavity,

```math
     \mathbb E\, t_{ij}
       \le \frac{C}{j}\sum_{p}p^{9/10}
       \le \frac{C M_i^{1/10}}{j},\qquad j\ge1 .
```

The sum counts messages with multiplicity. Smooth at $`n=\lceil h^{-21}\rceil`$ as in [the point comparison](recovery.md#comparing-point-conditioning-by-a-polynomial-kernel). Split its density at $`L=\lfloor 0.005 Q\rfloor`$. Independence across messages and the mixed-degree orthogonality in (5) there yield

```math
          \mathbb E|P_{\rm high}(v)|^2
          \le C_m L^{4-m}\prod_{i\in I}M_i^{1/10}
          =: E^2
```

uniformly in $v$, by summing $`j^{3-m}`$ over higher degrees. Here both messages and revealed spacers are averaged with respect to their product prior. The mean absolute low part is at most $`1+E`$ by nonnegativity of the full density.

For the low part on a great circle reproduce frequencies through $L$ by the kernel $`2F_{2L}-F_L`$, where $`F_s=|\sum_{j=0}^{s-1}e^{ijt}|^2/s`$. The coefficients of $`F_s`$ are $`(1-|j|/s)_+`$. Its derivative has normalized integral in absolute value at most $`2s`$, by Cauchy–Schwarz on the two factors and Parseval on the sum and its derivative. Thus the reproducing kernel costs at most $`10L`$ for the derivative. Integrating the derivative from $x$ to $y$ gives TV at most $`5hL(1+E)+E+o(1)`$, including the high contribution and smoothing error. A gap of at least $`0.10`$ forces $E$ bounded away from zero. This proves (1).

## Counting paths on the given rotations

For the upper bound take a maximal $`\eta`$-separated net of rotations in Frobenius norm with $`\eta=h/(1000d)`$, and another of points on the unit four-sphere in chord distance with the same spacing. Include the initial point $e$ in the latter. The first net has size $`O_d(Q^{10})`$ and the second $`O_d(Q^4)`$. For the first packing estimate, balls of radius $`s\lt1`$ have Haar mass at least $`c s^{10}`$. One elementary proof samples columns successively as for the upper bound. At each step use a spherical cap of radius $`s/100`$ about the next column of an adapted orthonormal frame. Starting at identity, rotate that frame in the remaining subspace to install the sampled column, fixing the earlier ones. Each of four changes costs at most $`2s/100`$ in Frobenius norm, with cap mass at least a constant times $`s^{4},s^3,s^2,s`$ respectively. The last column is set by orientation. Multiply, then translate. The sphere packing estimate follows directly from cap areas.

Map each gate label to a nearest rotation net element to its decoded matrix, with deterministic ties. The distance to the exact rotation on valid inputs is at most $`\eta+10\cdot 2^{-b}\le2\eta`$ eventually. Complete unused labels arbitrarily by net elements. For each slot and each rotation net element assign an independent uniform color among (2) in the design stage. Only its fixed color is used on observing the gate label.

A path chooses one net element per slot having the specified color at that slot. Start at $e$, apply each chosen rotation and round the point to the nearest sphere net element after each step. Accept at the end within chord distance $`h/4`$ of $y$. The scalar is the **number of accepted paths**. In one transition matrix add a unit for each rotation of the indicated color taking a given state to a given rounded state. Use a point mass to start and an indicator to finish. This is a single chronological train on the slot table with the stated width. The word of actual net elements is always accepted at $y$ and always rejected at $x$, since the accumulated error is at most $`3d\eta`$ and $`\|x-y\|=2\sin(h/2)`$.

The counting fact used twice below is the following. Fix all but $s$ slots of a potential path with $`1\le s\le d`$. Regardless of these fixed choices, at most $`C_d Q^{10s-4}`$ completions can be accepted, ignoring colors. Indeed choose $`s-1`$ further slots freely. The exact endpoint of any accepted net word is within $`h/4+d\eta`$ of $y$ without rounding. Thus the last free net rotation must map a specified unit vector into a specified cap of radius $`O(h)`$. Its disjoint rotation balls of radius $`\eta/3`$ have Haar mass at least $`c_d h^{10}`$ each and lie in the preimage of a slightly larger cap, of mass $`O(h^4)`$ by Haar invariance. At most $`O_d(Q^6)`$ such net rotations are available. This proves the fact for any positions.

## Extra paths and the full sup

This is separate random binning with joint decoding. Compare [Yassaee, Aref and Gohari, Lemma 1](https://arxiv.org/pdf/1203.0730#page=10) on reconstructing i.i.d. blocks. Here the number of sources is fixed, the resolution changes, and a path count must be controlled on **all** message words as well as on the two laws. We give the counting argument.

For each fixed actual input, expose the colors of its own net elements. Each other accepted net word differing in $s$ slots matches these colors with probability $`M^{-s}`$. Write $`R=\lceil\log Q\rceil`$. The expected number of such extra paths is at most

```math
  \sum_{s=1}^d \binom ds C_d Q^{10s-4} M^{-s}
    \le C'_d(\log Q)^{-3d-5},
  \qquad 10s-4-(10-4/d)s\le0 .
  \qquad (3)
```

Now fix any message word without conditioning on a true input. Consider sequences of compatible accepted paths, each introducing at least one new **slot and net element pair** not seen in earlier paths. For a specified prefix of fewer than $R$ paths, condition only on their required colors. For a new path introducing pairs at $s$ slots, the other positions have at most $R$ choices each among earlier pairs. Apply the counting fact to the new positions and use independence of the $s$ new colors. The conditional expected number of such extensions summed over $s$ is at most $`C'_d R^d(\log Q)^{-3d-5}`$ by (3). This is a bound for each specified sequence prefix. Summing over all prefixes inductively bounds the expected number of sequences of length $R$ by the $R$-th power of that quantity. No independence between different proposed paths is assumed.

If more than $`R^d`$ paths were present, such a sequence could be built greedily. Fewer than $R$ paths can supply fewer than $R$ used values per coordinate, whose Cartesian product contains at most $`R^d`$ paths. Hence the probability of a violation of the full sup bound is at most

```math
             M^d \left(C'_d R^d(\log Q)^{-3d-5}\right)^R=o(1)
```

since its logarithm is bounded above by $`O_d(\log Q)-\Omega_d((\log Q)\log\log Q)`$. This covers every possible message word.

By (3) and Markov, with probability tending to one the sum of the expected extra counts under the two endpoint laws is at most $`R^{-2d-2}`$. Fix a single coloring meeting this and the sup bound simultaneously. On the displaced law write the count as $`1+E_+`$, and at center as $`E_0`$. Its square is at most $`1+(R^d+1)E_+`$ and $`R^d E_0`$ respectively. This proves all claimed moment and clip estimates. Since $`\log R=O(\log b)=o(\ell)`$ the full sup meets even the original requirement. The large chronological state space remains. Indeed [the cut bound](cuts.md#consequences-for-two-cuts) prevents compressing this nonnegative integer count to the allowed widths when its clip can be cheaply replaced by the count itself on these laws, as shown next.

## Width of the particular count

The count agrees with its clip up to mean absolute error at most the mean extra count at each endpoint. It is bounded by $`R^d`$ everywhere. Thus the trace norm bound in [the two-cut test](cuts.md#consequences-for-two-cuts) forces middle versus ends rank at least $`c Q^2/R^{2d}`$ by the weighted Frobenius norm. In any chronological realization, the product of the two boundary widths dominates that rank. In particular even an optimal exact realization of this count has maximum width at least $`Q^{1-o(1)}`$. This closes the proposed control in both directions with respect to width class. It does not exclude a different real scalar with large signed fluctuations.

## Checks

[colors.py](colors.py) uses `python3.13 -B` with NumPy on three finite plane rotation subgroups with three slots. For each size it compares 500 random colorings to the exact conditional extra-count expectation, and on three colorings checks every message word against chronological matrix multiplication and the combinatorial path bound. It tests the counting mechanism in a lower-dimensional orbit, without the sphere asymptotics.

[Colors.lean](Colors.lean) verifies the Cartesian count bound by an injection, both second-moment inequalities and the exponent inequality in (3). Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0 -DwarningAsError=true`, gives only `propext`, `Classical.choice` and `Quot.sound` or subsets. Harmonic estimates, packing, expected counts and the uniform probabilistic proof remain hand arguments.
