# What changing the encoder must achieve

Use [the expanded function and live sets in (3)–(4)](pullback.md#input-and-price). The cost $t$ of a proposed representation of $F$ counts the number $N$ of new ports, the joint positive encoder and the two positive clips of one increasing bit on the independent ports, including the threshold. The final one-NOT assembly can also be included at cost three. The estimates allow every map and both clips to change, including the split. There is no requirement that the new threshold agree with the old guard.

## Filtering by shared signals

Choose any $b$ positive signals $W$ of joint gate cost $v$ on the expanded inputs. They can be internal wires, copies of old guards, new tests or selected outputs of the proposed map $P$. For internal wires take $v$ at most the whole encoder price. Put $`\mathcal W=W(Y)`$ and $`\nu=|\mathcal W|`$. For each $`w\in\mathcal W`$ and label $j$ use

```math
Y_{wj}=\{y\in Y:W(y)=w,\ P_j(y)=1\},\qquad
Z_{wj}=\{z\in Z:W(z)\ge w,\ P_j(z)=0\}.
\qquad (8)
```

Suppose at each pair (8) at least one [witness width](pivots.md#which-witnesses-suffice) is at most $`M/32`$, with either choice permitted separately. If $`r\ge16h`$ with $`h\ge1`$ and $`8^h\ge4\nu N`$, then

```math
S_0(f)\le 2s+16\nu(t+v+b+1).
\qquad (9)
```

For $`Y=\varnothing`$ simply use $A$ on the original inputs. Otherwise use one row for each $w$ with positive mask $`[W\ge w]`$, and one constant zero column. Only the winners with $`W(y)=w`$ are assigned to row $w$. The proof of [equations (5)–(7)](pullback.md#finite-estimate) needs a true answer in just one passing row for each winner. The assigned row suffices. On a live loser every passing row must give zero, which explains the inequality defining the second set in (8).

Explicitly, choose a positive separator $`Q_{wj}`$ of each pair with the short certificate bound on one side. Then

```math
F=A(D)\lor\left(B(D)\land
      \bigvee_{w\in\mathcal W}([W\ge w]\land g(Q_w))\right).
\qquad (10)
```

On a winner in its assigned row $`Q_w\ge P`$, and on a loser in any passing row $`Q_w\le P`$. Thus total monotonicity gives (10). We never compute a test for equality to $w$. Apply the same simultaneous restriction and array argument to these $`\nu N`$ functions. In each row include one copy of $W$ and at most $b$ ANDs. Thus the per-signal mask term in that proof is at most $`v+b`$, even if the encoder and masks shared everything. This gives (9). By duality one can instead count patterns on losers, taking equality on losers and testing all winners with smaller patterns.

### Consequences for an arbitrary redesigned DAG

* **A cut inside the encoder.** Cut the signals $W$ at their outputs, replacing all uses by constants $w$, and call the resulting positive map $`P^w`$. Repeated paths and downstream cuts are allowed. It equals $P$ on inputs with $`W=w`$, and is at most $P$ on inputs with $`W\ge w`$ by gate induction. Thus each $`P^w_j`$ is a separator of (8). It suffices that for each residual output at each attained pattern **either** all ones have short certificates **or** all zeros do. The proof does not charge for a separate supplied threshold per wire. It pays at most one full copy per pattern and the explicit bound in (9).
* **Any old guard wires.** On the live set the old guard is zero on all winners and one on all losers. By itself it therefore has just one pattern on winners. The same is true of any number of repetitions. More generally, if the port is a positive function of that guard and other signals, either guard setting gives the correct one-sided inequalities on the live pair. A different setting can be used per port. This recovers the [mixing observation (27)](https://github.com/amcnamara/research-complexity/blob/ab90b056fcf6bedc13bbb690bac801c51a3add12/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-cells/history.md#mixing-the-guard-settings-at-different-ports). The new certificate test applies also when the individual settings have different short sides, or only (8) admits short witnesses.
* **A set of exceptional labels.** In (4) with no masks take all ports for which **both** widths exceed $`M/32`$. Choose one representative per distinct function on $`Y\cup Z`$ as $W$. For each such port, (8) has an empty winner set or an empty loser set. All other pairs only shrink under the restriction in (8). Hence (9) applies, with $`v+b\le t`$. Writing $e$ for the number of distinct exceptional functions gives $`\nu\le2^e`$. Correlation matters even when there are many such functions, since (9) uses their actual number of patterns. In particular $`e\ge\log_2\nu`$.

A small example distinguishes a live witness from a global certificate. Take $`P_j=x_i\lor G`$ with $G$ the original guard on expanded inputs. On live winners and losers the raw coordinate $x_i$ suffices for (4). The full zero certificate complexity of $P_j$ can be large and the positive circuit for $G$ may be shared across all ports. None of these occurrences need be charged as separate difficult functions.

## Universal implications

Let the cost of the original one-NOT source be $s$ on $n$ variables. Consider the following restricted version of the assignment. On an input of length $l$, require the width bound at each (8) to be at most $`C(l+1)^{1-\delta}`$, for fixed $`C\ge1,\ 0\lt\delta\le1`$. Permit polynomially many achieved patterns and polynomial gate and length budgets for the auxiliary $W$. The bounds are in the input length plus source price. This includes no auxiliary signals, any logarithmic number of arbitrary signals, and larger banks with only polynomially many patterns. In particular, the portwise product condition $`C_0(P_j)C_1(P_j)\le C(l+1)^{1-\delta}`$ suffices without $W$. Even a bound on just the smaller factor, chosen separately, suffices.

**A universal polynomial answer with this condition is equivalent to universal polynomial last-NOT deletion.** One can use (4) on the whole true and false sets in place of the live sets, or the live sets of the supplied original circuit as above. Apply the hypothesized representation to the expansion (3), taking $`u=n+s+2`$, $`r=\lceil\log_2^2 u\rceil`$ and $M$ an odd integer within two of $`u^{4/\delta}`$. Then $`l=nr^2 M`$ is polynomial in $u$ and $`C(l+1)^{1-\delta}\le M/32`$ eventually. Since $`\nu N`$ is polynomial, $`r\ge16\lceil\log_8(4\nu N+8)\rceil`$ eventually. Now (9) bounds $`S_0(f)`$ by a fixed polynomial. Finitely many small sizes are harmless. Conversely use a positive implementation as the outer bit on the raw identity map and compute the two clips with any fixed weight split. Raw coordinates have width at most one in (4).

This includes the implication for **raw projections**, with repetitions and constants. The earlier [cell result](https://github.com/amcnamara/research-complexity/blob/ab90b056fcf6bedc13bbb690bac801c51a3add12/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-cells/result.md#what-the-equivalence-says) already gives that implication. Its [extension to positive ports](https://github.com/amcnamara/research-complexity/blob/ab90b056fcf6bedc13bbb690bac801c51a3add12/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-cells/ports.md#statement) assumes a bound on the product of two global maxima. Here one may mix arbitrary positive DNFs of short terms with arbitrary positive CNFs of short clauses. Their two global maxima may both be as large as the input length, as for an OR and an AND on all inputs. The new result also permits an entirely different witness function on the two promised sets. For an unrestricted encoder there is no known reason its live pairs must admit such a description.

## A quantitative distinction on the same functions

For this example alone, take the [reviewed two-child comparison](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#an-independent-level-comparison) under its sparse matching premise. It supplies an increasing bit $f$ on $`n=K^{o(1)}`$ inputs, with $`S_0(f)\ge K^{2-o(1)}`$ and two positive weight clips of price at most $K$ each, along unbounded $K$. Indeed for the first weight of the upper child as split, its two interval children equal the lower and upper clips of the parent everywhere, including outside the parent interval. This is the [same use of that comparison](https://github.com/amcnamara/research-complexity/blob/9a473dee7954a9263874e9c820d1ab7fd8927bda/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-sharing/transfer.md#retrospective-test-on-a-reviewed-power-gap). The full one-NOT source costs $`s\le2K+O(n^2)`$.

Use $`r=\lceil\log_2^2 K\rceil`$ and $M$ the largest odd integer at most $`K/(nr^2)`$ in (3). Then

```math
l=(1-o(1))K,\qquad M=l^{1-o(1)},\qquad
s_*\le l^{1+o(1)}.
```

A genuine unrestricted representation of $F$ simply computes the positive array map $D$ and uses $g=f$ with the supplied clips. This costs at most $`l^{1+o(1)}`$ jointly including length and full threshold. It is total off the image. In contrast, for **every** representation obeying (4) with the indicated width and one cell, including every raw projection, (5) implies

```math
t\ge l^{2-o(1)}.
\qquad (11)
```

Indeed for $`t\le l^2`$ the height condition holds for large $l$, and larger prices already suffice for the inequality. This lower bound is for the constrained representation price itself, allowing arbitrary new clips.

For **every** unrestricted representation with $`t\le l^{\alpha+o(1)}`$ for fixed $`1\le\alpha\lt2`$, take the exceptional labels described above. If $`\nu\le l^2`$ then the height condition of (9) holds and $`S_0(f)\le 2s+16\nu(2t+1)`$. For larger $`\nu`$ the next conclusion already holds. Thus

```math
\nu\ge l^{2-\alpha-o(1)},\qquad
e\ge (2-\alpha-o(1))\log_2 l .
\qquad (12)
```

Each of these $e$ different functions has **both** live witness widths above $`M/32=l^{1-o(1)}`$. The two bad witnesses need not be at the same input. Equation (9) also applies to any attempted replacement of this bank by shared internal signals with short residual witnesses. The [previous common-pattern result](https://github.com/amcnamara/research-complexity/blob/66995a67ec90014b9763ae37f09b6998597a6203/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/result.md#three-tests-of-the-criterion) detects large certificates of at least one value at scale $`l^{1/2-o(1)}`$ on a different array construction. The new example changes the raw substitution and raises the required scale on both sides. It gives a representation obstruction while displaying a cheap unrestricted representation. It does not refute unrestricted polynomial cost.
