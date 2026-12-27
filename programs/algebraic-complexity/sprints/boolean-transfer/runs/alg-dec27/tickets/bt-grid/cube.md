# What the Boolean inputs determine

**GRID · obligation `formal`.** The same parity state sum and label conventions as [the threshold proof](threshold.md) are used throughout. On the full cube, controlled multilinearization recovers the target for every implementation, without a degree assumption. On exact one-hot inputs the same control still forces a large cost, but extracting the target takes an extra step. The [stronger quantitative estimate](local.md) can replace the first proof's estimate with its stated premise.

## Two priced conversions for every supplied DAG

Use individual input bits and constants, binary addition and multiplication over $`\mathbb F_2`$ and free reuse. Translate ordinary AND, OR and NOT gates to $xy$, $`x+y+xy`$ and $`1+x`$, respectively, using at most three arithmetic gates apiece. Measure the following quantities **after** translation. If an affine input form has to be expanded, charge its binary additions before measuring. The implementation induces a function on all inputs, even if correctness was required only on a slice.

1. In the [baseline at e6cdacf](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/algebraic-complexity/BASELINE.md), $`V_v`$ is the set of variables syntactically below $v$, and $`O_v`$ the intersection of its child sets at a product, empty otherwise. Start with the empty context at the root. Send each distinct context $S$ at $v$ to child $a$ as $`(S\cup O_v)\cap V_a`$, obtaining families $`D_v`$. A circuit for the multilinear representative costs at most

```math
 K_{\rm tab}=4\sum_v\sum_{S\in D_v} 2^{|S\cup O_v|}.
```

The [independent review at e30ea21](https://github.com/amcnamara/research-complexity/blob/e30ea2166b74a540c1362026b44633bb003a2caa/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-check/review.md) covers this bound. Store the restrictions to $S$ for every assignment. At a product the extra overlap variables are fixed on both sides, so products have disjoint remaining variables. Interpolating a bit with $`p_0+x(p_0+p_1)`$ costs three operations. Thus each $`(v,S)`$ needs at most $`2^{|S\cup O_v|}`$ pointwise gates and at most $`3(2^{|S\cup O_v|}-2^{|S|})`$ interpolation gates. In particular, with $n$ nodes including leaves, at most $p$ contexts per node and $`|S\cup O_v|\le b`$, the bound is at most $`4np2^b`$.

2. The distinct [CONTEXT argument at 1189897](https://github.com/amcnamara/research-complexity/blob/1189897e9d8c1f29aee0ac37f2553ba099d65e91/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-context/proof.md) gives a second bound. A schedule starts at the root with empty $S$. Each state $`(v,S)`$ stops at a leaf, splits on an unfixed bit in $`V_v`$ to enlarge $S$ at that gate, or joins the child states with $S$ intersected with their scopes. Joining requires $`O_v\subseteq S`$. Count distinct states $J$ and bound by $R$ the maximum rank over $`\mathbb F_2`$ of the table of values of $v$, rows indexed by assignments to $S$, columns by assignments to $`V_v\setminus S`$. Include **all intermediate split states**. The bound is

```math
 K_{\rm rank}=JR(2R+3).
```

To see that this applies here, choose a basis of actual rows at each state, empty at rank zero. For each requested basis row, its two restrictions in a split are combinations of at most $R$ successor rows each. A join projects the actual assignment into each child, so again it needs just two combinations, followed by the gate. Each combination takes at most $`\max(R-1,0)`$ binary additions because coefficients are bits. A split then needs at most three gates, a join one. The resulting products have disjoint variables. Induction gives each selected row's multilinear representative. The only root row is itself selected unless zero. This is a nonuniform existence proof with no efficient basis search asserted. The baseline review does not cover this strengthening.

One can take $K$ to be either upper bound or the minimum over both methods and all valid schedules for that implementation. In both cases there is an arithmetic circuit of size at most $K$ whose output $B$ is multilinear and agrees with the supplied circuit on the entire cube. The bounds may be large even for easy functions.

## The same formal target from both domains

**Full cube.** A multilinear polynomial is uniquely determined by its values there, by induction on the variables using its two restrictions. The grid polynomial is already multilinear. Therefore $`B=Z_{G,Q}`$ as formal polynomials and $`K\ge L(Z_{G,Q})`$, where $L$ denotes exact binary circuit size with free affine inputs.

**Exact one-hot.** Uniqueness fails. For instance adding $`1+\sum_a X_{v,a}`$ at one vertex preserves this promise but changes the constant term. Still, let $`U_v=\sum_a X_{v,a}`$, and let $`\Pi`$ retain monomials with total degree exactly one in every vertex table. Then

```math
 Z_{G,Q}=\Pi\left(B\prod_{v\in V}(1+U_v)\right).
 \qquad (11)
```

For any one-hot choice $`\alpha`$, the coefficient of $`\prod_v X_{v,\alpha_v}`$ on the right is the sum of coefficients in $B$ on all subsets of that choice. There is exactly one way to fill its missing slots. Because $B$ is multilinear, this sum is its value on that one-hot input. Agreement identifies every coefficient of the target. The same argument covers at-most-one. This extraction uses the original alphabet, without substituting dummy variables into $B$.

The order of the operations matters. In one slot let $x$ be ordinary and $y$ the dummy. The multilinear term $xy$ vanishes on exact one-hot inputs. With one ordinary entry the dummy fill sends it to $x+x^2$, whose degree-one part is $x$. Taking that part directly would give the wrong answer. Multiplying the example by one chosen entry from each other slot gives the same obstruction on a grid.

Compute (11) by the subset convolution of [Goldman, Lemma 6.1](https://zenodo.org/records/24754647). At each gate keep components indexed by subsets of slots, discarding monomials of slot degree above one. They cannot contribute later. At products sum over ordered pairs of disjoint subsets, at most $`3^d`$ pairs, using one product and at most one addition per pair. Sums cost at most $`2^d`$. Allowing $N$ additions for all the $`1+U_v`$ and $d$ products gives

```math
 L(Z_{G,Q})\le 2\cdot 3^d(K+N+d).
 \qquad (12)
```

Consequently under EXT-CUT for the first proof's range, **every** implementation on either domain and every valid schedule obey

```math
 \log_q(K+1)\ge\Omega(\sqrt r)
```

as $`r\to\infty`$. Use (1) at $`h=0`$ on the exact polynomial circuit. The factor $`3^d`$ is $`q^{o(1)}`$ and $`N+d`$ is polynomial in $q$. Under EXT-PRICE and (6), (7) gives the stronger lower bound $`\Omega(r/\sqrt{\ln(2r)})`$ on $`\log_q(K+1)`$ by the same reasoning. In particular a polynomial-size translated DAG cannot have both polynomially many contexts and logarithmic maximum accumulated overlap. Nor can it have any schedule with both polynomially many states and polynomial intermediate ranks. The statement quantifies over redesigns because the argument applies afresh to each. It does not bound ordinary size alone. Indeed the strip circuit is small for fixed width on the slice and must incur a large conversion cost there under these premises.

## Powers and specialization

[Tickman, v1, 3 December 2026](https://zenodo.org/records/24810625), Theorem A(iii), treats a different high-rank one-hot example. Proposition B and Corollary 5.2 apply directly to the erasure test. Feed each input through $`t\ge1`$ repeated squarings, sharing each chain, for at most $tN$ extra binary gates on individual inputs. Every Boolean value at each original gate is unchanged. Every nonconstant monomial there has all exponents divisible by $`2^t`$. The component of degree below $`2^t`$ is constant, and the part with one variable per slot is zero. For the grid itself the degree becomes $`2^t d`$ and its multilinear representative is unchanged. The extra overlaps and states must be measured on the new graph, but (11) and the full-cube conclusion still apply. Conversely a formal cap alone does not control the overlap of a presentation. For example adding two copies of the square of the sum of all variables changes no formal coefficient and forces a full-overlap product in that presentation.

For the usual diagonal family with side and alphabet both $n$, pin all unused edges at one label and give each deleted vertex its unique compatible tuple. Set inconsistent entries to zero. This sends the **target** to a smaller $r$-square state sum, retaining $`Q\le n`$ labels, and sends a correct circuit to a correct circuit on the corresponding restricted domain. An at-most-one or exact one-hot test on the smaller grid extends to the same kind of test on the original grid. But an output degree cap $`n^2+h`$ only gives $`n^2+h`$ after specialization. Even a full-cube representative can add $`x^{n^2}+x`$ in a retained variable, keeping degree at most $`n^2`$ and leaving degree $`n^2`$ after projection when $`r\lt n`$. Thus (1) and (7) require their stated cap on the specialized representative. Neither follows for this larger family from a global degree cap with the same excess. On the full cube one can instead recover the exact multilinear target first via $K$, then project without a degree issue.

## Reopening condition

At degree $`d+|E(G)|`$ the cheap strip witness settles only a slice. An unrestricted cube lower bound would require more, for example a proof that any small full-cube implementation admits an equivalent one with affordable $K$, or a direct argument using the points with several active entries in a slot. No such implication is established here. The target bit is parity. This ticket does not assert that it tests existence or that it belongs to NP.
