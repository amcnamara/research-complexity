# Rounding and gate controls for the padding law

Use the [one-output model and padding law](padding.md). Suppose $f$ has a fully alternating maximal chain on $n$ bits starting at $`b=f(0^n)`$. No other chain needs to alternate. Then

```math
d(f)=\lfloor(n+b)/2\rfloor,\qquad
q=\lceil\log_2(1+\lfloor(n+b)/2\rfloor)\rceil .
```

This $q$ is the least feasible NOT count and is achieved at polynomial size given an ordinary polynomial-size circuit. The lower bound counts the falls on that chain. For the upper bound round $`|x|+b`$ **down** to parity $f(x)$ to obtain the score. Zero input has score $b$, and on every cover the unrounded value rises by one, so the score is nonnegative and nondecreasing. A cut at $j$ is automatic above weight $j-b$, false below, and requires only one layer of the ordinary circuit at equality. For a layer of weight $k$, push negations to literals by sharing both polarities of each gate. Replace $`\neg x_i`$ by $`[|x_{-i}|\ge k]`$ on that layer and use ordinary weight thresholds to force the two tails. Thus size $s$ for the ordinary circuit suffices for $`O((n+1)(s+(n+1)^3))`$ total gates using the common bisection. This argument also supplies an upper bound absent alternation.

For $p\ge2$ let $`M=2^{p-1}`$. The two entries in each cell are decreases and optimal NOT count.

| Length | Start zero | Start one | $F(n)-1$ |
|---|---|---|---|
| $`2^p-2`$ | $`M-1,\ p-1`$ | $`M-1,\ p-1`$ | $p-1$ |
| $`2^p-1`$ | $`M-1,\ p-1`$ | $`M,\ p`$ | $p-1$ |
| $`2^p`$ | $`M,\ p`$ | $`M,\ p`$ | $p$ |
| $`2^p+1`$ | $`M,\ p`$ | $`M+1,\ p`$ | $p$ |

At one bit the two phases require zero and one NOT respectively. Both constant functions need zero gates at every length. Ignored padding stretches a maximal chain with repetitions. Only active continuation justifies moving to the next row. For instance a single ignored bit on even parity at $`2^p-2`$ leaves $p-1$ NOTs sufficient. Continuing alternation costs $p$ at $`2^p-1`$.

**A residual of three is binding.** Start from five-bit even parity, with three falls and two NOTs. Prepend output bits $`1,0`$ as in the total-weight construction. This spends one fall, leaving only three of the four slots available at seven bits with two NOTs. The rounded allowance $`\lceil\log_2 3\rceil=2`$ would admit the original core, but that core needs four slots. The padded function has four falls and needs three NOTs.

## Three ranks on small examples

[Kardeş v1, proof of Theorem 6.3](https://arxiv.org/pdf/2612.00464v1#page=13) uses the maximum fall count $`d_x`$ up to a point and a second, band-limited rank

```math
j(x)=\left\lfloor\frac{|x|+1-f(x)}2\right\rfloor,\qquad R(x)=\max(d_x,j(x)-1).
```

At the feasible $F(n)-1$ budget the construction uses ordinary circuits for chain predicates under a containment premise. A small circuit for $f$ alone does not supply this step. Even padding the constant zero function out to three bits gives $R(111)=1$ while $`d_{111}=0`$ and the constant output has no NOTs.

[Fathi v1, Lemma 7](https://zenodo.org/records/25582128) orders the attained words of inputs to the NOTs of a **particular circuit**. Consider

```math
(x\land\neg y)\lor z
\ =\ (x\land\neg(x\land y))\lor z .
```

On $`000,100,110,111`$ the answers are $`0,1,0,1`$. The one fall exhausts the possible rank rise at one NOT. Both implementations are optimal in NOT count, using three and four gates respectively. At $010$, $`d_x=R(x)=0`$ but the respective transcript ranks are one and zero. Thus saturation leaves genuine choices off the chain, even at the first exceptional length allowing a positive $F(n)-1$ budget. On the chain itself every rise is forced since every available increment is needed.

## Replay

Run `python3 -B padding.py` in this directory. [The script](padding.py) builds and charges a binary circuit operation at each call, packs test answers into wire values and reads back each NOT input.

* For every table on zero through three data bits, zero through three control bits, all splits, all prefix and suffix words, both padding rules and zero or one spare slot, all **54,488** cases agreed. Direct dynamic programming over the full cube gives the chain maximum independently of the construction. The test checks the complete score, answer, restricted rank and NOT count. It uses monotone DNFs for tiny core cuts only.
* Symmetric alternation uses the shared counting recurrence and bisection at 26 distinct lengths $`2^p+i`$ with $`1\le p\le7`$ and $`i\in\{-2,-1,0,1\}`$. Each weight has one representative here. At six, seven and eight bits, total gate counts for starts zero and one are respectively $`(64,64)`$, $`(78,97)`$ and $`(113,113)`$. These are unsimplified construction costs, with no claim of minimum total size.
* The script also checks the two circuit transcripts, both constant wires and the three-slot failure.

The parity thresholds are classical. Compare [negation-limited symmetric functions](https://doi.org/10.1016/0020-0190(96)00115-9) and the weight scores of [Fathi §23](https://zenodo.org/records/25582128). These controls check the scope and rounding of the padding result.
