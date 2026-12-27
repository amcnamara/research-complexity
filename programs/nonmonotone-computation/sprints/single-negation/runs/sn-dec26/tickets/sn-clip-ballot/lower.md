# A negative answer for the full raw circuit

Under the [existing sparse matching premise](https://github.com/amcnamara/research-complexity/blob/7221a0b77fa483496de67a498862ce8a5deca1e9/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-meet-laws/prefix.md#finding-a-step-that-pays-for-both-covers), there is **no fixed polynomial** in block length and edge count that can multiply the supplied source size plus one and bound the raw ballot size at the proposed NOT budget. The proof uses the same [two-verifier patterns](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/forcing.md#from-two-verifiers-to-a-single-threshold) as the mark lower bound. The new input is the [change of the clip and the coupled labels](lift.md). In particular this proof uses no rise axiom on the transcript and gives the circuit all the original coordinates.

Use the exact model of [the construction](group.md). All binary gates and NOTs cost one, with free wiring, constants and sharing. Write $f$ for the starting bit on $n$ bits. Use $f'=g'$ on $N$ bits with the two positive clips $U',L'$ in (13). The endpoint $b'=N$ is allowed. One could equally take $`b'=N-1`$ in the instances below, since $g'$ accepts the all-ones input. Write $s'$ for the **whole** source price (12), including the threshold at $p'$. Place an independent raw $N$-bit word $`x_i`$ at every vertex. With $t$ edges and induced matching number $r$ define

```math
T'=\bigvee_{ij}\big(U'(x_i\lor x_j)\lor f'(x_i\land x_j)\big),
\qquad q=\lceil\log_2(r+1)\rceil,\qquad M=2^q-1.
```

## Finite extraction inequality

Use [the packing hypotheses from the parent](https://github.com/amcnamara/research-complexity/blob/deb0411ca509979189a16bdc53f79a333640c507/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-raw-ballot/extraction.md#a-quantitative-implication-for-every-raw-circuit). On $a$ public bits there is a yes and no problem of minimum positive separator size $B$. A projection marks private slots with pairwise disjoint endpoints. Its marks are uncomplemented bits or constants. On each yes word there is a packing of $`L_+`$ marked slots. On each no word there is a packing of $`L_-`$ edges apart from **all** marks. A packing is an induced matching in the full fixed pattern, and apart means disjoint with no cross. Assume $`1\le L_+\le M`$ and $`L_++L_-\gt M`$.

Use as $F$ in (11) the graph on **all potentially marked slots**, with adjacency for a conflict in this pattern. For the resulting single $f'$, put $`P=S_q(T')`$. Then

```math
P+1\ge\min\left\{\frac{S_0(f)}{2(n+1)L_+},\ \frac{B}{2(a+1)}\right\}.
\qquad (18)
```

The first numerator is the exact positive price of the **old** bit on $n$ inputs. In particular no new lower bound for the enlarged seed is needed.

### Positive cuts and a hard one-draw law

Suppose $`S_0(f)\gt 2(n+1)L_+(P+1)`$. By the [greedy cover argument](https://github.com/amcnamara/research-complexity/blob/deb0411ca509979189a16bdc53f79a333640c507/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-raw-ballot/laws.md#what-exact-hardness-buys), there is a law $`\mu`$ on maximal rejections of $f$ on which every positive cover of size at most $P$ of $f$ accepts with probability greater than $`1-1/(2L_+)`$. Otherwise at each step choose such a cover rejecting at least $`1/(2L_+)`$ of the still uncovered maximal rejections under the uniform law there. After $`2(n+1)L_+`$ steps fewer than $`2^n\exp(-(n+1))\lt1`$ would remain. The conjunction would compute $f$ exactly. By property 3 of [the lift](lift.md#projections-and-the-joint-drawing), the same acceptance bound holds for every positive cover of $f'$ of size at most $P$ on **each** slot marginal. Restriction along each fixed projection gives a cover of the old bit with no increase in price.

Take any raw circuit of size $P$ for $T'$ with at most $q$ NOTs. Let $W$ be the numerical word of the inputs to its NOTs in topological order, first digit most significant. It is in $`[0,M]`$ and increasing. For every $i$, the even cut $`[W\ge i]`$ and odd cut $`[2W+T'\ge2i+1]`$ each cost at most $P$ positively. To see this, freeze the NOT outputs to the complements of the comparison digits. Start with one for the even cut or the frozen circuit output for the odd cut. In reverse order OR with the frozen guard for digit zero and AND for digit one. The first unequal digit has its correct prefix, so it decides. On equality the initialization decides. Each removed NOT pays for one binary gate. Out-of-range cuts are constants. This is the [frozen-cut argument](https://github.com/amcnamara/research-complexity/blob/deb0411ca509979189a16bdc53f79a333640c507/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-raw-ballot/extraction.md#positive-cuts-of-arbitrary-redesigns).

### A comparison that uses the actual circuit

Set all blocks to zero except the endpoints of marked slots, which both receive that slot's value from the joint drawing (17). All such inputs reject. Each edge join is zero, a single rejection, or the rejecting join of two conflicting slot values. Its meet is smaller. Both the words and their joint law are fixed independently of the public input. After fixing a drawing, each resulting raw bit is a constant or a mark bit.

Start at any rejecting configuration of occupied edges with all other blocks zero and $`W\ge i`$. At an edge apart from all occupied edges vary both endpoints from zero to the same fresh word $z$. The new answer is exactly $f'(z)$. The diagonal gives that bit and all other changed terms are bounded by it. Therefore the odd cut at $i$ on this substitution is a positive cover of $f'$ of size at most $P$. On a rejection, passing it forces $`W\ge i+1`$. This reasoning uses monotonicity of $W$ and the actual output, with no condition on the guards chosen by the circuit.

* On a no word, if $`W\ge L_+`$ then use the $`L_-`$ apart edges in succession. At each step any one of the hard slot marginals gives a rejecting value passing the new odd cut with positive probability. Fix such a value and continue. This would force $`W\gt M`$. Thus every drawing gives $`W\lt L_+`$. No joint sampling condition is needed for this extension.
* On a yes word, first fill only the chosen $`L_+`$ marked packing. Its slot values are mutually independent by (17), so even at each fixed successful history the conditional failure probability is at most $`1/(2L_+)`$. With probability at least $`1/2`$ the packing raises $W$ to at least $`L_+`$. Filling the remaining marks with the same drawing can only raise $W$. The argument does not condition on the values outside the packing.

Use $`2(a+1)`$ independent drawings and OR the resulting positive even cuts at $`L_+`$. The probability of missing any yes word is at most $`2^a 2^{-2(a+1)}\lt1`$, while every no word always fails. Hardwire successful drawings. This gives $`B\le2(a+1)(P+1)`$ and proves (18). All randomness is eliminated. The circuit deciding the ballot was arbitrary.

## Substitution of the published controls

Use the [fixed-power comparison (5)–(6)](https://github.com/amcnamara/research-complexity/blob/7221a0b77fa483496de67a498862ce8a5deca1e9/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-meet-laws/prefix.md#finding-a-step-that-pays-for-both-covers) on its **active** dimension $n$. As in that comparison, assume only the [degree-three matching theorem at the reviewed pin](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L82-L107) and ordinary polynomial-size matching. This gives unbounded $n$, fixed $`c\gt0,\rho\gt1`$, and

```math
K\ge 2^{cn/2},\qquad s=(1+o(1))K,\qquad
u=n^{O(1)},\qquad S_0(f)\ge K^\rho .
\qquad (19)
```

Here $K$ is the old lower clip price. The ordinary computation of $f$ is just the old matching computation clipped at the upper endpoint. We also have $`K\le n2^n`$ by the positive disjunction of minimal accepting terms.

Independently use the [published sparse separator instance](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/forcing.md#matching-instances) on shore size $n^2$, with 32 copies per atom and slack zero. Use [the enlarged padding](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/ballots.md#one-deletion-and-the-full-input). Thus $`a,t,L_+,L_-,m=O(n^2)`$, $`B\ge2^{\Omega(n^2)}`$ and $`t\lt2^{q+1}`$. The two group counts times 32, with padding added on the no side, have sum $`M+32`$. The first-side private slots have conflict degree at most $`28\cdot32=896`$. All hypotheses of (18) hold, including the single fixed joint drawing before any marks.

Take any fixed integer $`A\gt\max(4,32/c)`$ in (11). We have $`N=n^{O(1)}`$. By (12) the selection overhead is at most $`2^{4n/A}n^{O(1)}=o(K)`$. Keeping the old supplied copies in the source gives

```math
K\le s'\le Kn^{O(1)},\qquad
S_q(T')+1\ge\frac{K^\rho}{n^{O(1)}}.
\qquad (20)
```

For the second inequality both entries of the minimum in (18) exceed or equal this last bound, since $`K\le n2^n`$. Consequently $`S_q(T')/(s'+1)`$ exceeds every fixed polynomial in $`N+t+1`$. These are total increasing bits and fully charged sources. Having a large source would be insufficient without the comparison to its actual size in (20).

## The adjacent budget and polynomial-size sources

With $q+1$ NOTs one can use [the direct counts](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/ballots.md#one-deletion-and-the-full-input) on the new raw blocks. Test the join overrides. With no override, the number of meets passing $L'$ exceeds the number passing $H'$ exactly on acceptance. Two unary tables and binary selection therefore cost

```math
S_{q+1}(T')\le O\big(t(N+s')+t^2\big)\le K^{1+o(1)}.
\qquad (21)
```

The threshold table for the count uses $`t\lt2^{q+1}`$.

One may also insist on polynomial price in the raw length. Fix any real $`z\gt1`$ and enlarge the raw length per vertex to $`N_1=\lceil K^{1/z}\rceil`$. OR the new coordinates into $g'$, use endpoint $N_1$ and keep split $p'$ on the full new input. The new lower clip is $L'$ OR the new bits. The new upper clip is $U'$ OR the conjunction of the full high threshold with the OR of new bits. This follows by separating the case when all new bits are zero. The threshold only needs $`O(p'N_1)`$ gates by counting up to $p'$. Setting all new bits to zero recovers the old ballot. Since $p'$ and $t$ are polynomial in $n$, (20) and (21) yield

```math
s_{\rm padded},\ S_{q+1}(T_{\rm padded})\le N_1^{z+o(1)},
\qquad S_q(T_{\rm padded})\ge N_1^{z\rho-o(1)} .
\qquad (22)
```

The total input length, after omitting isolated vertices, is also $`N_1^{1+o(1)}`$. This is a fixed power loss. A universal polynomial in the source size with a larger exponent, and the sprint's superpolynomial deletion question at a fixed source exponent, remain open.
