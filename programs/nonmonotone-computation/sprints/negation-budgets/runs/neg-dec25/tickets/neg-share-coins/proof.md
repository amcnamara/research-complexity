# Recovering all outputs of a randomized selector

**SHARE · reuse · candidate.** One more NOT than the [deterministic recovery bound](../neg-share/proof.md) always suffices at polynomial size. It can be necessary even at unlimited size, with an ordinary binary reader and four fair external coin flips. The loss comes from requiring all answers to be right on the same trial.

## Quantifiers and bounds

Let $S$ be total on $n$ data bits $x$ and an address $a$. Fix $`t\ge 1`$ addresses $`a_i`$ and write $`V_i(x)=S(x,a_i)`$. The circuits have binary AND and OR, unary NOT, arbitrary depth and sharing, free inputs, constants and wires. A trial draws one circuit independently of the input. Every draw has at most $s$ gates, including at most $k$ NOTs. We assume

```math
\forall x,a\qquad \Pr[C(x,a)=S(x,a)]\ge 2/3.
```

Put $`B=2^k-1`$, $`D=tB`$ and $`Q=\lceil\log_2(1+D)\rceil`$. A **record** is an attained word of inputs to the NOT gates in fixed topological order. Count records over data inputs separately for each vector circuit. All size bounds below apply to every draw including unsuccessful ones.

| Required success for each data input | Sufficient records | Sufficient NOTs |
|---|---|---|
| Each answer separately with probability at least $`2/3`$ | $`D+1`$ | $Q$ |
| Whole vector with probability at least $`2/3`$ | $`2D+1`$ | $`\lceil\log_2(2D+1)\rceil`$ |
| Exact whole vector, nonuniform | $`3D+1`$ | $`\lceil\log_2(3D+1)\rceil`$ |

All three cost polynomially many gates in $`n,t,s`$ with an absolute exponent. The probabilistic rows can be implemented from independent samples of circuit descriptions and extra fair bits. The statement concerns a distribution on bounded circuits. Compiling all outcomes into a single circuit with random input wires would require separate accounting.

For $`D\gt 0`$, $`2^{Q-1}\le D\lt 2^Q`$, so the second row costs $`Q+1`$. For $`D=0`$ all rows are positive. For $`t=1`$ the original trial already solves the joint problem. The [examples](examples.md) prove the one-gate loss in general and attain the last two record bounds on growing families. They do not assert optimality for every pair of parameters.

## Error events and direct repetition

Fixing all the addresses in one sample and applying the deterministic construction preserves its entire vector of answers, hence the first row. If a single sample already succeeds everywhere on the requested word with probability at least $`2/3`$ for each $x$, this proves joint success at $Q$. Merely using common coins does not ensure it. For a zero target, a table wrong at one uniformly random address out of four is right with probability $`3/4`$ at each address and always wrong somewhere. Independent samples per address can give joint success only $`(2/3)^t`$ when every marginal is tight.

A baseline is to use $`m=O(\log(t+1))`$ independent trials and take a positive majority at each address. The trials may be shared across addresses. For odd $`m\ge18\ln(3t)`$ the probability of any mistake is at most $`t\exp(-m/18)\le 1/3`$ by the bounded independent sum inequality and a union bound. Applying deterministic recovery to the $tm$ restrictions costs at most

```math
\left\lceil\log_2(1+mD)\right\rceil
\le Q+\lceil\log_2 m\rceil
```

NOTs. Counting by AND/OR comparators gives size $`O(tm(B+1)(s+1)+(mD)^2+tm^2)`$ when $`mD\lt n`$. Otherwise the data inversion shortcut below gives $`O(n^2+tm(s+m+1))`$. Different trial descriptions cause no difficulty because their positive cuts can be combined in one sum. We next remove the dependence of the NOT overhead on $m$.

## Two positive sums per answer

For any restriction of a sampled circuit let $u$ be its numerical NOT input word, first gate most significant, with leading zeros if needed, and let $c$ be the output. Every threshold of $`2u+c`$ is positive with size at most $s$. To compare with $2v$ or $`2v+1`$, freeze NOT outputs to the complements of the proposed bits of $v$. Start with one or with the frozen answer, respectively. Sweep backwards over the frozen inputs of the NOTs, combining by OR at a zero of $v$ and AND at a one. The first disagreement decides the comparison, and earlier equalities propagate it. If all bits agree the initial value decides. Each step uses a gate freed by freezing. Out-of-range comparisons are constants. This is the transcript cut argument of Fathi, Lemma 7.

Take an integer $`h\ge 1`$ and set

```math
M=(18B+9)h,\qquad d=(6B+1)h,\qquad L=(6B+4)h=M/3+h.
```

Use the same list of $M$ sampled circuits for every address. Subscripts $`i,p`$ denote address and sample. Form two integers at each address by unary counting

```math
A_i=\sum_{p=1}^{M} u_{i,p},\qquad
Z_i=\sum_{p=1}^{M}(u_{i,p}+c_{i,p}).
```

The even cuts at $`2,4,\ldots,2B`$ sum to $u$ and the odd ones at $`1,3,\ldots,2B+1`$ sum to $`u+c`$. Sorting their bits with positive comparators supplies all thresholds of both totals. Use the rank $`r_i=\lfloor A_i/d\rfloor`$. Its cuts are just $`[A_i\ge jd]`$. The choice of integers gives

```math
(3B+1)d=BM+h\gt A_i,\qquad M-L=L+d.
```

Thus $`0\le r_i\le 3B`$ on **every** list. Call the list good at $x$ if every address has at most $L$ errors there. For such a list, on cell $`r_i=j`$,

```math
V_i(x)=[Z_i\ge(j+1)d+L]. \qquad (1)
```

Indeed, on a zero the vote count is at most $L$ and $`A_i\lt(j+1)d`$. On a one it is at least $`L+d`$ and $`A_i\ge jd`$. No subtraction of monotone quantities is needed in the circuit. In particular a positive odd cut of the exact score $`2r_i+V_i`$ on good inputs is

```math
[r_i\ge j+1]\lor \big([r_i\ge j]\land[Z_i\ge(j+1)d+L]\big).
```

The gap between the two possible vote ranges pays for one full rank cell. This is why adding samples need not multiply the inversion budget.

## One choice of levels for the whole vector

Let $`G=\sum_i r_i`$, $`G_{-i}=\sum_{a\ne i}r_a`$ and $`R=3D+1`$. Obtain their thresholds by sorting the relevant rank cuts. For a proposed level $`0\le g\lt R`$ use the positive answer

```math
P_{g,i}=\bigvee_{j=0}^{3B}
\left([A_i\ge jd]\land [Z_i\ge(j+1)d+L]\land [G_{-i}\ge g-j]\right).
\qquad (2)
```

A nonpositive threshold is true. When $`G=g`$, the first and last tests force $`j=r_i`$ and (1) gives every answer on good inputs. This is the common sum construction of Fathi, Proposition 11, applied after rounding.

For any nonempty set of retained levels, sort them and bisect the list. At each split compare $G$ with the first level of the upper half. At a given depth OR all these comparisons gated by their active interval flags. Invert that one wire. Use its two polarities and the parent flags to propagate the child flags. Carry finished leaves forward with zero further comparison bits. Initially the root alone is active. Induction gives one active path, even in gaps between retained levels. Select (2) by the final flags. If the true $G$ was retained it is found. With $J$ leaves the NOT cost is at most $`\lceil\log_2 J\rceil`$. Each path fixes every comparison bit including padding, so at most $J$ records occur.

**When addresses share a rank.** If the addresses split into $b$ fixed groups with identical NOT input words within each group for each sample and every $x$, the same list gives identical $`A_i`$ there. Sum a single rank per group and exclude that group in the last test of (2). Keep the separate $`Z_i`$. All bounds using $D$ in the last two rows can use $bB$ instead, even with different error events. In particular $`2b\le t`$ restores the original joint NOT ceiling. The group criterion is sufficient and requires no independence between addresses.

## Success, uniform sampling and cost

For independent circuit draws the failure probability at fixed $x$ is at most

```math
t\exp(-2h^2/M)=t\exp\big(-2h/(18B+9)\big).
```

This uses [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) at each address with expected errors at most $`M/3`$. Taking $`h=(18B+9)(n+t+1)`$ permits a union bound over $`2^n`$ inputs with failure probability below one. Fix such a list nonuniformly and keep all $R$ levels for the exact row.

For an effective randomized construction take $`h=(18B+9)\lceil\log_2(8tR)\rceil`$. Sample a fresh list as part of the circuit draw. Its failure probability at any given $x$ is at most $`1/(8R)`$. Retain $`J=2D+1`$ consecutive levels modulo $R$ with independent uniform starting point, then put them in ordinary increasing order for bisection. Conditional on any list, each level has retention probability

```math
J/R=2/3+1/(3R).
```

One may draw the starting point by taking a uniform integer from zero through $`H-1`$ modulo $R$, with $H$ the smallest power of two at least $`12R^2`$. The retention probability drops by at most $`R/H\le 1/(12R)`$, by counting residues. The list and rotation losses together are less than $`1/(3R)`$. This proves the joint row, with fair additional bits even at the rounding boundary. Fixing a good list for all inputs also works if only nonuniform existence is required.

For $`D\lt n`$, sorting $w$ bits costs $`O(w^2)`$ binary gates. A per-draw bound including all the decoders is

```math
O\left(tM(B+1)(s+1)+tM^2(B+1)^2+
 (t+1)R^2+Rt(3B+1)\right).
```

This counts frozen sweeps, two sorts per address, the sum sorts and selection, then (2). Here $`B\le n`$ and the two choices of $M$ are polynomial. The same estimate works whenever $B$ is polynomially bounded.

**Large declared budgets.** When $`D\ge n`$, sort the $n$ data bits and bisect their weight by the same method. This uses at most $`n+1`$ records and $`\lceil\log_2(n+1)\rceil`$ NOTs. The leaf flags supply the complements of the sorted bits by prefix ORs. Reverse each comparator, with high output $`u=a\lor b`$ and low output $`v=a\land b`$, using $`\bar a=\bar u\lor(b\land\bar v)`$ and its symmetric mate. With both signs of every input one can compute both signs throughout any trial using only AND and OR, swapping wires at a NOT. For a fresh list use the first majority bound. For exact nonuniform recovery take odd $`m\ge18(n+\ln(3t)+1)`$ and union bound over all data, fixing a successful majority list. Cost is $`O(n^2+tm(s+m+1))`$, also for $`n=0`$. Thus no exponential enumeration in a large $k$ is required. With grouped ranks use the smaller budget to decide the shortcut.

See [counterexamples and the scalar converse](examples.md), [the monotone case and one-NOT elimination](monotone.md) and [verification and prior work](checks.md).
