# One more monotone observation changes the answer

Use [the independently reweightable construction](weights.md) with its original uniform weights. The lower bound holds even when arbitrary weights are available within each list and the converter need only compute the leaf selected by the second list for a successful threshold decision on the first. Here is a comparison at the **same lists and on the same host**. Give the decision at each leaf access to one additional Boolean function of the raw input. Charge explicitly for computing it. The leaf index may still be a function of the second vector alone.

With $E,G,F$ from [the middle layer](decision.md#putting-the-hard-score-inside-a-full-witness), that bit is

```math
I=G\lor(E\land F).
```

It is a raw monotone function of size $`O(P^3)`$. Define two new scores by

```math
\begin{aligned}
p_* &=\begin{cases}
\min(p,1/4)& I=0,\\[0pt]
\max(p,3/4)& I=1 ,
\end{cases}\\[0pt]
q_* &=\begin{cases}
1/2 & 1/4\lt q\lt3/4,\\[0pt]
q&\text{otherwise}.
\end{cases}
\end{aligned} \qquad (15)
```

These are nondecreasing in the respective arguments. Outside the middle weight, both scores are at most $1/4$ below and at least $3/4$ above, so (15) is unchanged there. At the middle weight $`1/4\le p\le3/4`$ and $q$ is in the **open** interval. The latter requires a fixed half of the second slots to be one on invalid encodings, as specified by the default in the construction. For every valid data choice the replaced interval has positive even length and contains both answers. Calibration gives exactly half ones. The two scores there are therefore $`1/4+F/2`$ and $1/2$. The difference on each legal sign has the required direction and magnitude at least $`1/(32M)`$ everywhere. In fact, on the full cube the modified scores are given exactly by

```math
4p_*=(u_0\lor E)+(u_0\land G)+2I,\qquad
4q_*=(v_0\lor E)+(v_0\land G)+E+G . \qquad (16)
```

As before, OR and AND inside a mean operate on each test separately. Thus we can **implement** just (16), with no gate to evaluate the hard data or calibration patterns. Match each outside list of length $128T$ with a constant number of copies and the same number of repeated raw bits. With joint cost $g$ for the outside lists before clipping, the cost including clipping, sorting the two lists, computing $I$ and selecting thresholds is

```math
g+O(P^3+PM^2\log^2 P).
```

Take $32M$ equal bins for $`q_*`$ and compare $`p_*`$ to each chosen midpoint, as in [the binned method](decision.md#assumptions-and-conclusion). The answer at a leaf is nondecreasing in $p$ and $I$ and the selected leaf depends only on the original second vector. Use $32M-1$ parallel NOTs or $`\log_2 M+5`$ adaptive NOTs. The original endpoint and adjacent requirements also hold with the new decisions and cuts. The new observation is shared once.

## A concrete cost separation at the eighth power

Let $`M=2^{\lceil\log_2(P+1)\rceil}`$. For each raw weight $`0\le j\le P`$ use the positive test for the total span decision $Y$ clipped to weight $j$, constructed in [the unconditional control](decision.md#scope-unconditional-control-and-escape). Averaging them gives $`u=(|X|+Y)/(P+1)`$. The mean of the positive raw weight thresholds one through $P$, padded with a zero, is $`v'=|X|/(P+1)`$. Use

```math
u/2,\qquad v'/2+1/(4(P+1)).
```

These convex means have difference $`(2Y-1)/(4(P+1))`$. Round multiplicities to total length $128T$ on each side, taking floors on nonzero tests and filling any deficit with a constant zero. Each mean changes by at most $`(P+3)/(128T)\lt1/(16M)`$ for large $P$. They meet the outside hypothesis $`1/(8M)`$ and cost $`g=O(P^4)`$ jointly by sharing repeats. Use these specific lists as $u_0,v_0$ **before choosing the hard table**. Their middle-layer behavior after clipping in the two outside quarters is constant, exactly as in [the reweighting proof](weights.md). Thus the same counting argument supplies one hard table with these cheap outside lists.

Consequently for each fixed $`b\gt5`$ and all sufficiently large orders, independent successful reweighting and choosing a leaf from the second vector for a threshold decision on the first can require $`\Omega_b(P^{b+3})`$ gates. Adding the single raw bit $I$ permits $`O(P^4)`$ gates on these very lists, below literal $P^8$. The new circuit still has $`O(P)`$ parallel or $`\log_2 P+O(1)`$ adaptive negations in this example. If the aim is only unrestricted separation, the [known grouped selector](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) already fits the cap with five saved negations and no prescribed leaf.

## A test for using this distinction

For $M=o(P)$, (16) fits literal eight if the two outside lists have joint cost at most $`(1-c)P^8`$ for some fixed $`c\gt0`$. The additional term is then $`o(P^8)`$. There is no general reason from $`\eta_s\ge1/M`$ alone that the outside lists can be made cheap. Worse, one is allowed to choose different lists in a proof of sufficiency. This is the first missing implication. The construction identifies a limitation of a lower-bound method as well. Charging all wired tests, or freezing every decision to a threshold of the first supplied score, may overprice a separator that can use even one additional positive observation. No positive or negative conclusion for the unrestricted exponent gap follows from this example.

## Checks on the score change

[Escape.lean](Escape.lean) proves monotonicity and the three integer cases of (15) used in (16), in units of one over four times a common denominator. The middle hypothesis on the second count is strict at both ends. Closing either end of the interval in (15) would instead move an outside score at that endpoint. [The finite controls](checks.py) check both endpoints, vary the two outside counts independently, and verify (16) for all middle counts allowed by these inequalities with denominators one through eight. They cover 93,112 cases. Neither check constructs the lists or certifies the asymptotic gate counts.
