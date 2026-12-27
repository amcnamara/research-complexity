# What the simulation gives for Goldman

All results here use exact binary arithmetic DAGs over $`\mathbb F_2`$ with free variables, constants and reuse. The [support calculation](correction.md) itself works over any field. No efficiency statement here assumes that polynomial equality can be tested from samples. The numerical rates are **conditional** and concern minimum formal size. All logarithms are binary unless indicated.

## The intermediate circuit

[Goldman's 2 December draft](https://zenodo.org/records/24754647), Definitions 2.1–2.2 and Theorem 5.1, uses $N$ variables, $d$ rows and excess $h$ (his $n,d,e$). For every circuit $P$ of size $s$ with output polynomial of degree at most $d+h$, it supplies a circuit $Q$ of degree at most $d+h$ with

```math
 \Pi_R Q=\Pi_R L(P),\qquad
 C(Q)\le 2^{4h+2}N^h(s+h+1).
```

Here $L$ replaces each positive exponent by one and $`\Pi_R`$ retains exactly one variable from every row and no others. This statement needs no agreement promise. His additional formula conclusion uses a field-size hypothesis.

**Section 10, question 3.** The [new construction, (1)–(5)](correction.md) gives such a $Q$, simultaneously for every choice of $d$ rows. The partial expansion sends each monomial only to terms with its own support, allowing cancellation. On supports of size at least $d$ it gives the exact multilinearization. Its exponent in $N$ is $o(h)$ when $`s=N^{o(h)}`$, $N\ge2$, under EXT-UP. Indeed apply [the fixed-order bound (8)](width.md) for each fixed $`\epsilon\gt0`$, then let $`\epsilon`$ tend to zero in the exponent ratio. In particular, for polynomial-size sources the full $N^h$ loss is unnecessary under this premise. This says more about the dependence on $s$ than the bound $`(N+s+2)^{o(h)}`$ alone.

For arbitrary $s$, the improved exponent in $N$ in (8) comes with a power $`K_\epsilon`$ of $s+2$. We have no uniform bound $`N^{o(h)}(s+h+1)`$ for all sizes and no formula simulation here. When the size cost dominates, one can always retain Goldman's original estimate. The price $`2^d((d+1)^2 C(Q)+1)`$ in [equation (6)](correction.md) is for **extracting** the whole transversal polynomial and is absent from this comparison.

Here is an explicit interpolation of the two resource scales. Under EXT-CROSS, put $`b=1+\log_{2N}(s+2)`$. For $`1\le h\le N`$ one can achieve

```math
 \log_{2N}(1+C(Q))
 \le O\left(\frac{h+b}{\sqrt{\log(2+h/b)}}\right).
 \qquad (11)
```

Take the largest order from [the finite sequence](width.md) at most $`\min\{h^{1/5},h/b\}`$. When this minimum is sufficiently large, its logarithm has order $`\log(2+h/b)`$ since $b\ge1$, and the selected logarithm differs by at most a constant factor. Then $`rb\le h`$ and (7) there gives (11). If the minimum is bounded, $h/b$ is bounded by a constant as well. Goldman's estimate gives (11) in that range. This is a nonuniform gate bound.

## Transferring a formal lower bound

Suppose $a$ tends to infinity, $q\ge2$, and a transversal polynomial $f$ satisfies

```math
 \log_q(1+C(f))\ge c a,\qquad
 \log_q(2N)\le B,\qquad
 d=o(a\log q)
 \qquad (12)
```

for fixed positive $c,B$. Assume agreement of $P$ and $f$ on all assignments with at most one active entry per slot and zero outside, or on the full cube. Then (5)–(6) give $`\log_q(1+C(Q))\ge ca-o(a)`$. In fact we need only $`\Pi_R L(P)=f`$.

* Under EXT-UP, for every fixed $D$ and all $`h\le Da`$, $`\log_q(s+2)=\Omega(a)`$. Take $`\epsilon B(D+1)\lt c/4`$ in (8). The implied constant may depend on $D$. The same conclusion at $h=0$ uses $Q=P$.
* Under EXT-CROSS, for $`1\le h\le N`$ the bound (11) implies

```math
 \log_q(s+2)\ \ge
 a\,2^{-O(1+(h/a)^2)}-O(1).
 \qquad (13)
```

To see this, multiply through by $`A=\log_q(2N)`$ and use $`A b=A+\log_q(s+2)`$. In the denominator this gives $`\log(2+hA/(A b))`$. If $`A b\ge ca/(4K)`$, where $K$ bounds the constant in (11), we are done. Otherwise (11) and the lower bound for $Q$ give $`hA\ge ca/(4K)`$ and

```math
 \sqrt{\log(2+hA/(A b))}
 \le O(1+h/a),
```

using $A\le B$. Thus $`A b\ge hA\,2^{-O(1+(h/a)^2)}`$, proving (13). In particular if $`h=o(a\sqrt{\log a})`$ then $`\log_q(s+2)\ge a^{1-o(1)}`$. For each fixed $`0\lt\eta\lt1`$ the same argument gives an exponent of at least $`a^{1-\eta}`$ for $`h\le c_\eta a\sqrt{\log a}`$ and sufficiently small $`c_\eta\gt0`$.

## Square grid

Take the state sum $`Z_{G,q}`$ over the square grid of side $`\ell`$, with $`d=\ell^2`$ vertex slots, each indexed by its incident edge labels in $[q]$. Sum over all global edge labelings the product of the corresponding vertex entries. Let $`\ell\to\infty`$. We have $`N\le dq^4`$. The following separate lower premises both imply (12) for the listed $a$ because exact size dominates degree-component border size and the stated widths absorb the slot cost.

| External formal lower premise | Range | Scale $a$ | Excess allowed for $`\log_q(s+2)=\Omega(a)`$ with EXT-UP | Excess giving $`\log_q(s+2)\ge a^{1-o(1)}`$ with EXT-CROSS |
|---|---|---|---|---|
| [OpenAI, grid circuit theorem, 24 November](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/grid.tex#L11-L16) | $`\ell^2\le(\log q)^{1/3}`$ | $`\sqrt\ell`$ | $`O(\sqrt\ell)`$ | $`o(\sqrt{\ell\log\ell})`$ |
| [Huang v2.1.0, Theorem A and Section 2.7](https://zenodo.org/records/25536683) | $`\log q\ge C\ell^2\sqrt{\ln\ell}\ln\ln\ell`$ | $`\ell/\sqrt{\log\ell}`$ | $`O(\ell/\sqrt{\log\ell})`$ | $`o(\ell)`$ |

The constants in the fourth column may be arbitrary fixed multiples. The first case of [Goldman's Corollary 7.1](https://zenodo.org/records/24754647) gives the circuit conclusion up to a particular small multiple of $`\sqrt\ell`$ under the first lower premise alone. Combining the original Theorem 5.1 with Huang already works up to a sufficiently small multiple of the second scale, as [SYNTH observed](https://github.com/amcnamara/research-complexity/blob/272fc07cc712ecef34af97d212dcfe8732d2cc4b/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-synth/sources.md). The extra upper premise in this ticket trades the source exponent against a larger excess.

For the grid-specific threshold in question 1 see the [separate GRID argument](https://github.com/amcnamara/research-complexity/blob/9ef75adcdb7945b5d330f9afded7ff617e97d1de/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-grid/return.md). With its own EXT-PRICE hypothesis and $`\log q\ge C d(\ln(2d))^{3/2}`$, it already excludes polynomial size at **all** $`h=o(d)`$, even on exact-one inputs. The present theorem applies to arbitrary transversal targets and pays for formal recovery. At $`h=|E(G)|`$ none of the displayed grid comparisons establishes hardness on the full cube. That leaves Goldman's question 2 open.

## A cost that persists before extraction

There is a lower comparison for question 3 even for the **intermediate** circuit in Theorem 5.1. It uses $h=d$ and sources of size $2N-1$. The lower estimates are separate from the upper premises above. They apply to an arbitrary circuit $Q'$ with the prescribed transversal coefficients, regardless of its degree.

Start with a loopless multigraph with $n$ vertices, $m$ named edges and no isolated vertices. Use alphabet $[q]$. Let $E_v$ be the incident edges at $v$, $`d_v=|E_v|`$, and $`T_v=[q]^{E_v}`$. Make **one slot per incidence** $`(v,e)`$ with variables $`Y_{v,e,a}`$ for $`a\in T_v`$. Use the [two formulas of the incidence construction, (5)](https://github.com/amcnamara/research-complexity/blob/6ede85da7472b3fc53913232e1ce48517d7b3001/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-product/lower.md#one-input-per-incidence-and-local-tuple) and put $P=AB$.

```math
 \begin{aligned}
 A&=\prod_v\sum_{a\in T_v}\prod_{e\in E_v}Y_{v,e,a},\\[0pt]
 B&=\prod_{e=uv}\sum_{j=1}^q
       \left(\sum_{a\in T_u:\ a_e=j}Y_{u,e,a}\right)
       \left(\sum_{b\in T_v:\ b_e=j}Y_{v,e,b}\right).
 \end{aligned}
```

Each reads every variable once and has one occurrence per slot in every monomial. Both factors are nonzero and homogeneous. Consequently $`N=\sum_v d_v q^{d_v}`$, $`d=2m`$, $`\deg P=2d`$ and the product of the two binary formulas has $`2N-1`$ gates.

On an at-most-one assignment an empty slot kills both factors. Otherwise $A$ checks that the tuples are constant across incidences at each vertex. The factor $B$ checks the shared edge coordinates. Thus $P$ agrees there with

```math
 f=\sum_{\ell\in[q]^{E(G)}}\prod_v\prod_{e\in E_v}Y_{v,e,\ell|_{E_v}}.
```

The global labeling is unique whenever both checks pass. By (5), $`f=\Pi_R L(P)`$. In $f$ keep one designated incidence at each vertex as its vertex table $X$ and send all other variables to one. The result is exactly $`Z_{G,q}(X)`$. Apply this **after** (6). For any $`Q'`$ satisfying $`\Pi_R Q'=\Pi_R L(P)`$,

```math
 C(Z_{G,q})\le C(f)\le 2^d\big((d+1)^2 C(Q')+1\big).
 \qquad (14)
```

For perspective, [Goldman's Theorem 8.1](https://zenodo.org/records/24754647) already gives linear-size sources at excess $m$ for bounded-degree simple graphs on the at-most-one domain. Its oriented marginal checks also apply to separately named parallel edges by testing each coordinate. That argument with vertex slots suffices for the order of the lower estimates below. The incidence choice here enforces the extra syntax of two read-once factors.

**EXT-EXP.** Use [Zhou v3, Theorem 6.22, (45)](https://arxiv.org/pdf/2611.38525v3#page=119) as in [the expander estimate and existence proof, (7)](https://github.com/amcnamara/research-complexity/blob/6ede85da7472b3fc53913232e1ce48517d7b3001/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-product/lower.md#expanders). For each large even $n$ take the degree-32 bipartite family there. It has balanced edge boundary $`\Omega(n)`$, $`m=16n`$ and $`h=d=32n`$. For $`w=\log q\ge Cn\sqrt{\log(2n)}`$ the lower estimate for $`\log(1+C(Z_{G,q}))`$ has main term $`\Omega(w\sqrt n)`$ and error at most $`O(n\sqrt{w\sqrt{\log(2n)}}+\log n)`$. Take $C$ sufficiently large. Since $`\log N=\Theta(w)`$, (14) absorbs only $`O(n+\log n)`$ on the log scale. Hence

```math
 1+C(Q')\ge N^{\Omega(\sqrt h)} .
 \qquad (15)
```

**EXT-POWER with NO-PORTS.** A stronger comparison requires a separate geometric hypothesis, namely the absence of ports in characteristic two in the sense of [OpenAI, Section 2.2 and Theorem 3.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf#page=8). We use only the branch with that hypothesis. See [the exact assumptions and routing construction, (8)](https://github.com/amcnamara/research-complexity/blob/6ede85da7472b3fc53913232e1ce48517d7b3001/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-product/lower.md#a-stronger-rate-under-a-separate-geometric-hypothesis). For $`n_0=2^l`$, it uses $`n=2n_0`$ vertices of degree 35 with $`h=d=70n_0`$. The cited tensor $T$ has order $`n_0`$ and side $p$ with $`\log p=\Theta(n_0 l^{3/2})`$.

We spell out a width extension so the alphabet can grow at **fixed** $h$. Use the grouped tensor power $`T^{\otimes u}`$ for any integer $`u\ge1`$ in the cited substitution, with symbol set of size $`p^u`$. The same routes carry at most $`n_0 l`$ symbols per edge. Thus $`q=p^{u n_0 l}`$ suffices. The substitution into the graph produces the polynomial of the grouped power $`T^{\otimes u n_0}`$. It uses at most $`p^u\sum_v q^{d_v}`$ extra additions, since each local linear form has at most $`p^u`$ terms and coefficients zero or one. By the all-powers assertion of Theorem 3.1 the cost including those additions is at least $`p^{\Omega(u n_0^2/\sqrt l)}`$. Now $`\log N=\Theta(u n_0 l\log p)`$. Both the polynomial preparation and (14) are absorbed for sufficiently large $`n_0`$, uniformly in $u$. This gives

```math
 1+C(Q')\ge N^{\Omega(h/(\log h)^{3/2})}.
 \qquad (16)
```

Neither (15) nor (16) gives such a lower comparison for sources required to match $f$ on the full cube. On the one-edge graph with two labels take $`Y_{u,e,0}=Y_{u,e,1}=Y_{v,e,0}=1`$ and $`Y_{v,e,1}=0`$, using labels zero and one. Then $A=0$ and $f=1$. For a higher-degree vertex start with the all-zero labeling and enable one additional tuple in just one incidence, changing a different coordinate of that tuple. Its edge marginal becomes zero in the binary field, while only the original labeling contributes to $f$. Run `python3 -B incidence.py`. [The check](incidence.py) verifies 17,859 at-most-one assignments across a single edge, a two-edge path, parallel edges and a triangle. On each graph the one-extra-entry test gives zero versus one.

## Dependence on the chosen excess exponent

Consider a uniform-in-parameters comparison, for every $`0\lt\epsilon\lt1`$ and **all** $`1\le h\le N`$, with a prefactor $`A_\epsilon`$ independent of $N,h,d,s$,

```math
 1+C(Q')\le A_\epsilon(2N)^{\epsilon h}(s+2)^{K_\epsilon}.
 \qquad (17)
```

Under EXT-CROSS one can take $`A_\epsilon=1`$ and $`K_\epsilon\le 2^{O(\epsilon^{-2})}`$. Indeed choose the first allowable order in (7) with $`K/\sqrt{\log r}\le\epsilon`$. Then $`\log r=O(\epsilon^{-2})`$. For $`h\ge r^5`$ the second term of (7) costs a power $`O(r)`$ of $s+2$. For $`h\lt r^5`$ use only reachable identifiers and the $`(s+2)^{O(h+1)}`$ bound at the end of [the finite proof](width.md).

There are conditional constraints in this normalization. At any fixed large admissible $h$ in (15) or (16), take $N$ to infinity via $q$, with $`s=2N-1`$. On dividing logarithms by $`\log N`$, the prefactor disappears, while the right side contributes $`\epsilon h+K_\epsilon`$ in the limit.

* Under EXT-EXP, (15) forces $`K_\epsilon\ge c\sqrt h-\epsilon h`$. Taking $h$ near a sufficiently small fixed multiple of $`\epsilon^{-2}`$, rounded down to a multiple of 64, gives $`K_\epsilon=\Omega(1/\epsilon)`$.
* Under EXT-POWER and NO-PORTS, (16) forces $`K_\epsilon\ge c h/(\log h)^{3/2}-\epsilon h`$. Take $`h=70\cdot2^l`$ with $l$ the integer part of a sufficiently small positive multiple of $`\epsilon^{-2/3}`$. For small $`\epsilon`$ the first term is at least $`2\epsilon h`$, giving $`K_\epsilon\ge 2^{\Omega(\epsilon^{-2/3})}`$.

The all-excess quantifier and the restriction on $`A_\epsilon`$ matter. For example these tests do not exclude a bound linear in $s$ with an unspecified $`N^{o(h)}`$ multiplier, since the threshold for a specified exponent could skip the chosen $h$. There is also no Boolean lower bound without a premise controlling all functional realizations.
