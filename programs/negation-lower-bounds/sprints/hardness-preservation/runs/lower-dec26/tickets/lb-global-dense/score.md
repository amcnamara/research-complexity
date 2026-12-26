# Charging a pattern against two visits to the other side

Work with the two full balanced Hall classes and [the joint experiments](mix.md). The estimates will be applied to arbitrary subfamilies of them. Keep the input to every test on a **full** class when using a circuit lower bound.

## Premise and common price

Fix $`0\lt\gamma\lt1`$ such that exact perfect matching at side $l$ needs strictly more than $`2^{\gamma l}`$ positive binary gates for every sufficiently large $l$. This is the complete-board consequence of the [Cslib Frontier external Lean input at the December 25 pin](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81), with a smaller exponent to absorb input and constant counts. See [price conversion and balanced padding](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/patterns.md#price-and-hardness-throughout-this-ticket). Use the following [prior candidate (14)](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/channels.md) under this premise. At parameter $l$ every positive test of size at most $`2^{\eta l}`$ has

```math
\min\{\Pr_{\rm plant}[\text{accept}],\Pr_{\rm negative}[\text{reject}]\}
\le\theta_l,\qquad
\eta=\gamma/1000,\qquad \theta_l=(\log_2 l)^{-1/24}. \qquad (3)
```

This uses the projection argument with retention probability $1/64$, the two full uniform laws and hard smaller matching instances. It is a hand result with partial checks. Its assertion about **two densities** is stronger for our purpose than a bound on their sum.

Let a single nonuniform positive map have $N$ output bits $f_i$ at a joint price $S$, with free constants, wires and fan-out, binary AND and OR, unrestricted depth, sharing and redesign. Assume

```math
S+N+1\le 2^{\eta h/32},\qquad
\theta=\theta_h,\qquad L=\lceil\log_2(1/\theta)\rceil. \qquad (4)
```

Every score test below uses one copy of the map and at most $`2(N(L+h)+1)^2`$ more gates. For each hardwired placement in either experiment this is at most $`2^{\eta l}`$ eventually since $`l\ge h/4`$. The substitutions and relabellings use wires and constants only. Also $`\theta_l\le2\theta`$ eventually.

## A common estimate for the two directions

Choose one of the following settings. Each scored event refers to a value of a map output. The score on a word is the sum of the weights of its scored events.

| Scored event | Single visit | Two partner visits | Experiment |
|---|---|---|---|
| output one | plant | negatives | tripled board |
| output zero | negative | plants | padded board |

Choose any set of coordinates for which each scored event has probability at most $`\theta`$ under the **full single** law. In particular (3) allows partitioning all coordinates between the two settings. Let $B$ be any subset of the **partner** class, of density at least $`\alpha/2`$. Here $`0\lt\alpha\le1`$ is fixed, or more generally $`\theta^{1/8}\le\alpha\le1`$ eventually. Define

```math
z_i=\Pr_{\rm partner}[B\ \text{and event }i],\qquad
U=\sum_i z_i,\qquad
w_i=L+\min\{h,\lceil\log_2(1/z_i)\rceil\}. \qquad (5)
```

At zero frequency set $`w_i=L+h`$. These are unconditional masses on $B$, with no contribution from inputs outside $B$. The weights are hardwired nonuniformly, without a membership test for $B$.

There is an absolute constant $K$ such that for

```math
\lambda=K\alpha^{-3} L\sqrt\theta=o(1)
```

we have, over the full single class,

```math
\Pr\!\left[\sum_{i:\ \mathrm{event}\ i} w_i\gt\lambda U\right]\le \alpha/4.
\qquad (6)
```

This conclusion controls **typical scores**. It gives no bound on the expected score of the discarded inputs.

## Proof

For $`z_i\gt\sqrt\theta`$ there are at most $`U/\sqrt\theta`$ coordinates, each of weight $`O(L)`$. The expected single score on them is $`O(L\sqrt\theta\,U)`$ by the assumed single-event bounds.

On the remaining coordinates, call the single score $W$. Let $V$ be the weight of events holding on **both** partners, counted as zero unless both partners belong to $B$. Apply [the pair bound (2)](mix.md#laws-and-claims) to each event intersected with $B$. It gives

```math
\mathbb E V\le D\sum_{z_i\le\sqrt\theta}
w_i z_i\left(z_i+\min\{1/r,rz_i\}+r^{-6/5}\right)
=O(L\sqrt\theta\, U). \qquad (7)
```

Indeed $`w_i z_i=O(L\sqrt\theta)`$ in this range by (5) and monotonicity of $`z\log_2(1/z)`$ near zero. Also $`w_i\min\{1/r,rz_i\}=O((L+\log r)/r)`$, splitting at $`z_i=r^{-2}`$ and using the same monotonicity below it. Finally $`w_i r^{-6/5}=O(h^{-1/5})`$. All three estimates are uniform, including for frequencies much smaller than $`2^{-h}`$.

Set $`T=\lambda U/2`$. Both the single score on the first group and $V$ exceed $T$ with respective probabilities at most $`\alpha^3/256`$ by Markov, choosing $K$ sufficiently large. If $`U=0`$ both are zero almost surely by the expectation bounds, and we use $`T=0`$.

Consider the event $`A=\{W\gt T\}`$ on the single class. If it has density at least $`\alpha/8`$, then by [(1)](mix.md#laws-and-claims), for large $h$,

```math
\Pr[\text{single in }A,\ \text{both partners in }B]
\ge\alpha^3/32-O((\log h)^{-1/2})\ge\alpha^3/64. \qquad (8)
```

In the zero setting interchange the names of the two events in (1). The errors in (8) and $`2\theta`$ are $`o(\alpha^3)`$ in the stated range.

To contradict (8), test the smaller core at **one common threshold** for the remaining coordinates. Evaluate the joint map on its image under the fixed experiment placement.

* In the one setting accept when $`W\gt T`$. The single plant is contained in the image of the core plant. The image of the core negative is contained in both negative partners. If the single is in $A$, both partners are in $B$ and $`V\le T`$, the core plant passes and the core negative fails.
* In the zero setting accept when $`W\le T`$. The core negative image is contained in the single negative. The core plant image contains both plant partners. On the same event the core negative has zero score above $T$, while the core plant has zero score at most $T$. Thus the test again accepts the plant and rejects the negative.

For the first setting use a threshold of $`\lfloor T\rfloor+1`$ on the weighted sum of ones. For the second use a threshold of total remaining weight minus $`\lfloor T\rfloor`$ on the weighted sum of **ones**. Nonpositive and unattainable thresholds are constants. Repeating each wire by its weight and counting by unary prefixes gives the price in (4), with no NOT gates.

Conditional on the placement the core draws are independent and uniform. The probability that the test accepts the core plant and rejects the core negative is the product of its two success probabilities, at most $`2\theta`$ by (3). The only other way for the event in (8) to occur is $`V\gt T`$. Therefore its probability is at most $`2\theta+\alpha^3/256\lt\alpha^3/64`$, a contradiction. The two single-score groups now give (6) by a union bound.

## Pattern count

Each retained word of score at most $`\lambda U`$ has a pattern, the set of its scored positions. Their number $M$ satisfies

```math
\begin{aligned}
M&\le 2^{\lambda U}\prod_i(1+2^{-w_i}),\\[0pt]
\log_2 M&\le\lambda U+(\log_2\mathrm e)\theta(U+N2^{-h})
\le 2\lambda U+o(1).
\end{aligned}\qquad (9)
```

Indeed every retained pattern contributes at least $`2^{-\lambda U}`$ to the product expansion, and $`2^{-w_i}\le\theta(z_i+2^{-h})`$. The truncation at $h$ keeps the test price small. The additive error is uniform by (4). The unweighted number of scored positions on each retained word is also at most $`\lambda U`$ because each weight is at least one eventually.

## Checks

[Score.lean](Score.lean) proves the pointwise alternative between a successful core comparison and an expensive intersection, and the averaging inequality given conditional independence and the two-density bound. Run from this directory with the pinned sibling mathlib project.

```sh
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && ~/.elan/bin/lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Score.lean")
python3 -B score.py
```

Both public declarations passed Lean 4.19.0 with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. [Finite checks](score.py) test 57,375 threshold decisions including the zero polarity and 13,888 dyadic code bounds. The laws, gate count, tail estimates and asymptotics are hand proofs.
