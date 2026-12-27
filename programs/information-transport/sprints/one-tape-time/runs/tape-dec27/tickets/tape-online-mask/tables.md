# Why this bit does not yet give a bound for raw tables

ONLINE · [One-bit theorem](movement.md) · Candidate structural obstruction

The [program target](../../../../../../STATE.md) sees an $N$-bit truth table in increasing binary order for $`N=2^m`$. The answer asks for circuit size at most $S$. It receives no independent requests. The first missing premise is an identified family of these **actual** table inputs on which the two sides can vary freely enough to force the mixed sign test (2) with sound substitutions and comparable motion. A direct reduction instead would have to preserve the exact decision, pay for every step needed to supply the ordered table and account for the work tape on which the decision is made. Changing only the interpretation of the final output bit supplies neither premise.

Here are two limitations of the direct reduction. The second applies even when the encoder keeps an arbitrary amount of information. Neither assumes injectivity of the table map.

## A state class forces many different YES outputs

Suppose a deterministic encoder emits an $N$-bit word in order on each pair stream. Membership in a fixed set $B$ of those words must agree with one specified value of $F$, on **all** inputs. Write $K$ for the number of distinct emitted words in $B$. At the cut after the first $k$ pairs, with $`k=2^{\lfloor\log_2 n\rfloor-1}`$, suppose the output factors as

```math
\alpha(P)\ \Vert\ \beta(c(P),Q)
\qquad (23)
```

for prefix $P$, suffix $Q$ and retained state $`c(P)`$. This simply requires that the emitted prefix is append-only and all information consulted about $P$ later is in the state. Include any visible length, tape placement or feedback needed to meet this condition.

Fix **any** first $k$ requests. In a common state class let $s$ distinct first data strings occur. Then

```math
K\ge s(s-1)/2 .
\qquad (24)
```

Set all remaining data and all requests beyond the next $k$ positions to zero. Vary the intervening request vector $Z$. For prefix data $X$ the answer is $`a(X)+Z^{\mathsf T}UX`$ with $U$ the invertible block of [the rank proof](rank.md#two-ways-to-get-rank). Its rows as functions of $Z$ are different for distinct $X$. Thus the emitted prefixes within this state class are distinct. They have equal lengths because one fixed continuation supplies the same remaining output and the total length is fixed.

If the vectors $UX$ in the class span dimension $d$, there are exactly $`2^d\ge s`$ distinct response columns as $Z$ varies, since adding the offset vector $a$ preserves the count. Two different columns require different suffix outputs. Choose one representative of each. Every nonzero row vector $UX$ has half its entries of either sign on these columns. At most one row vector vanishes. All selected outputs are distinct across the resulting grid of equal-length concatenations, giving (24) for either choice of the YES bit.

For example, every state has conditional probability at most $`(1+\sqrt{2K})2^{-k}`$ on uniform prefix data, for each fixed prefix mask. A reduction retaining just $r$ bits needs $`r\ge k-\log_2(1+\sqrt{2K})`$. This is a width bound at one cut. A large retained state could in principle be revisited many times.

## Head moves for an explicit encoder

Now require an actual one-tape encoder in the [same model](movement.md#machine-distribution-and-guarantees) with an extra append-only output, no feedback, emitting a bounded number of bits per step. Charge its work-head moves from blank through the end of emission and halt. The output can be arbitrarily delayed. Assume $`1\le N\le n^{O(1)}`$. Put

```math
p=\lfloor\log_2 n\rfloor,\qquad
\lambda=\log_2\big((p+2)(1+N/n)\big),\qquad
c'=\left\lfloor\frac{2^{-15}n}{\sqrt p\,\lambda}\right\rfloor .
```

If $`\log_2 K\le n/(1024\sqrt p)`$, then except on a $`2^{-\Omega(n/\sqrt p)}`$ fraction of the uniform inputs with the selected YES bit, this encoder alone uses

```math
\Omega\!\left(\frac{n^2}{\sqrt p\,\lambda}\right)
\qquad (25)
```

moves. This includes the order of (6) for $`N=O(n)`$ and at least $`\Omega(n^2/p^{3/2})`$ for arbitrary polynomial length. The same fast-mass upper bound before conditioning applies to the existence of any sound certified emitting path if every path ending with an output in $B$ certifies the chosen bit and at most $K$ distinct such words occur.

**Proof.** In the wide and narrow cases of [the movement proof](movement.md#cutting-a-completed-path), replace $c$ by $`c'`$ and keep $w$ unchanged. Include the emitted YES word **once**, plus the output length immediately after each crossing step and at any prefix stop. For a log of at most $d$ crossings these extra fields contribute a factor at most

```math
K(N+1)\binom{N+d}{d}.
\qquad (26)
```

For each given event count the output cursors are nondecreasing. Every retained visit now emits exactly its prescribed substring. This includes zero-length pieces, outputs on the crossing step itself, and the suffix after a partly emitted prefix. All pastes produce the recorded full word. The mixed inputs must therefore have the same value of $F$. No output comparison is performed by the path under study.

In (11) multiply the wide term by (26) at $`d=c'`$ and the narrow term at $`d=2c'`$. For $`d=c'`$ the combined log cost of the two cursor lists and constant crossing fields is at most $`(2+o(1))c'\lambda`$, by the binomial bound and $`\log_2(1+(n+N)/c')\le\lambda+O(\log\lambda+1)`$. Here $`\lambda\to\infty`$ and $`\lambda=O(p)`$. The length and coordinate fields cost $`O(p)`$. Adding the log image size still leaves a positive constant fraction of $`r_*=n/(256\sqrt p)`$. For $`d=2c'`$ these costs, including the image, are $`o(n)`$ and the strip and exterior price is at most $`19n/256`$ against rank $`k\gt n/4`$. Both exception terms are exponentially small in $`n/\sqrt p`$. The chosen bit has probability bounded below by a constant under [the uniform law](rank.md), giving the conditional assertion.

**Why the output cursor matters.** Four alternating visits can divide the same word `0101` as `0|1|0|1` or as `|0|10|1` with an empty first piece. The two sides have the same aggregate output lengths in both decompositions. Keeping the odd visits of the first and the even visits of the second yields `0001`. This tests the inference from lengths alone. It makes no assertion that a given encoder realizes both decompositions in the same class.

## Applying the obstruction

For the target basis of binary AND and OR, unary NOT and unrestricted fan-out, allow inputs, both constants and the choice of output for free in an upper count. Naming types and earlier wires uses at most

```math
\log_2|B|=O((S+1)\log_2(m+S+2))
```

bits for the catalogue of YES tables in the sense of its log cardinality. This count also bounds a convention that charges some of these resources. No exact-decision threshold is shifted. If $`N=\Theta(n)`$ and $`S=\lfloor N^\mu\rfloor`$ for any fixed $`0\lt\mu\lt1`$, even this whole catalogue has log size $`o(n/\sqrt p)`$. Thus bounded-state direct encodings fail (24), and any exact explicit one-work-tape materialization already pays (25). A transducer followed by another machine on its own independent work tape would also need a charged simulation of both on the original tape.

The [published SCALE comparison](../tape-scale-stream/cut.md) at `c22967b1cf437c538e90a44fade3707fc50ad16b` studies a different source cut and variable emission lengths. [Li, Theorem 3.1, v3](https://rstation.ai/problems/p_vs_np/papers/2/v3) and [v4 of 25 November, §3.2](https://rstation.ai/problems/p_vs_np/papers/2) already give an additive YES-image charge for a high-threshold MCSP source and deterministic globally correct materialization. Here the source is masked parity, the image is used in a crossing log, and the conclusion concerns physical movement on typical selected inputs. No lower bound on deciding a given raw table follows. An exact table decider has no obligation to emit any such encoding. The [nondeterministic guess control](../../../../../../LITERATURE.md#what-the-recent-preprints-already-claim) also precludes importing an unchanged all-accepting-path proof with a uniform positive exponent gain at small thresholds.

[Integer checks](catalogue.py) cover 65,808 nonempty classes of distinct linear rows up to dimension four for both choices of bit, and 6,434 monotone cursor vectors plus the four-visit example. Run `python3 -B catalogue.py` here. All transducer and counting deductions are hand arguments subject to review.
