# Independent review of apex coverage and break heights

| Question | Verdict |
|---|---|
| Can the output requirement be dropped at the cost of one more bit in the source graph? | **Confirmed** under the stated output decomposition. $`L(k)\le S(k+1)`$ for every $`k\ge2`$. |
| Does a polynomial bound on first coordinates suffice for polynomially many break heights? | **Confirmed** for polynomial size. With $s$ gates and integral cap $B$, at most $sB$ heights occur on any one fixed real line in $a$. |

**Scope.** The sole review target for `ac-check`, linked to `ac-transfer`, is [the pinned proposal](https://github.com/amcnamara/research-complexity/blob/ba9058d93680e78278d3ff088fb9dc27c48f7d00/programs/geometric-complexity/sprints/exact-apex-coverage/TRANSFER.md) at `ba9058d93680e78278d3ff088fb9dc27c48f7d00`. I checked lines 5–25 and the scalar break definition, coordinate sufficiency and slope count in lines 31–37. The file hash matched the pin. No verdict on the intervening implication, other applications or subsequent work.

I had no prior exposure to the argument. Before seeing the source I froze tests of mixed terms, projection and sharing, and of repeated changes at equal or simultaneous slopes. I checked the face restriction by tracking minimum multiplicities in the finite term sets instead of differentiating.

## 1. Coverage under the stated summand hypothesis

Write $`p(x)`$ for the single bits and distinct unordered pair products, $`c_x=(0,p(x))`$ and $`e=(1,0)`$. An open wall has $`a=p(x)^\top y\gt p(t)^\top y`$ for every other word $t$. The target graph needs a physical maximum with a nonpoint maximizing face at each generic wall price. Only equalities within one wire matter for genericity, and their vertex differences must be parallel to $`e-c_x`$.

**Adverse case.** Dropping mixed prices too soon can lose every witness. Take $k=2$, extra bit $z$, mixed prices $`w_1,w_2`$ on $`zx_1,zx_2`$, and

```math
(a,y_1,y_2,y_{12})=(1,1,-3,-9).
```

In payload order $00,10,01,11$ the scores are $`0,1,-3,-11`$. This is the open wall for $10$. Consider the hull of all eight correlation points, formed by a chain of binary hulls starting with the point for $`(z,x)=(1,10)`$, each point formed from inputs and zero using only additions. At the output add $h+h$ with $`h=\max(w_1,w_2)`$ shared. The even addition preserves parity on every integer input.

If both mixed prices are simply wired to zero, the first point scores $2$, strictly above every other point. Every chain maximum has a singleton maximizing face and $h$ has two identical projected inputs. The wall price is generic for this graph. Among projected word points the only equalities are between the two points scoring $1$, with difference $`\pm(e-c_{10})`$. All other wires are points or copies of the hull. Thus raw substitution fails even the generic requirement. Also, the added term forces **minimum mixed degree two** at the original output. Discarding every positive degree there would discard the entire output.

**Check of the actual restriction.** Before convexification, give each wire the finite nonempty set of its formal slopes. Inputs give points, addition gives all pair sums and maximum gives union. Their convex hulls are the wire polytopes since convex hull commutes with set addition. Let $`m(v)`$ be the sum of the mixed coordinates of a slope $v$ and let $`\pi`$ forget them. At each wire retain the projected terms of **least** $m$, recording that minimum for the proof. Their convex hull is exactly the projection of the face minimizing $m$, since a convex combination at the minimum uses only minimizers.

* At an input, project a mixed coordinate to zero and keep each other input.
* At an addition, the two minima add. A pair attains this sum exactly when both terms attain their minima. Keep the addition.
* At a maximum, bypass it to the child with smaller minimum if unequal. For equal minima, keep the maximum, which takes the union of the projected sets before convexification.

These rules are the gatewise version of the fixed direction pricing all mixed coordinates at $-1$ in the pin. All choices use only the original graph. The minima, term sets and negative prices incur no graph operations. A bypass redirects every use to the same surviving wire. A repeated operand can still feed both ports. One topological pass therefore defines **one** graph for every price with at most one gate per old gate.

Write $R$ for the correlation hull on $`k+1`$ bits and $`F(P)`$ for the minimizing face of $m$ on $P$. For a valid output the ticket grants $`P=R+2J`$ with $J$ a nonempty lattice polytope. The minimum on $R$ is zero since $`m=z\sum_i x_i`$ on words. Precisely the words with $z=0$ or empty payload survive. The restricted output is

```math
\pi F(P)=\pi F(R)+2\pi F(J)=K+2\pi F(J),
\qquad K=\mathrm{conv}\bigl(\{e\}\cup\{c_x\}_x\bigr).
```

At any open wall for $x$, the maximizing face of $K$ is $`[e,c_x]`$. Fix any maximizer in $`2\pi F(J)`$. Adding that same point to both endpoints keeps them distinct and maximizing, even when the extra face has ties. The first nonpoint maximizing face in topological order cannot occur at an input or at an addition of two point faces. It occurs at a surviving physical maximum. This proves coverage on the full open wall, so the genericity exclusions of the **new** graph cause no difficulty. Apply the construction to a minimum source graph. The output decomposition is assumed throughout this comparison. In the adverse case its projected extra face is just zero, so this restriction restores the lost tie.

## 2. Distinct heights across the graph

Fix any real $y$. Each vertex is a nonnegative integer vector, because the formal slopes above have these properties and every vertex is a formal slope. Under the coordinate cap, each gate value is the maximum of finitely many affine functions $`ma+b`$ with $`m\in\{0,\ldots,B\}`$. Here $b$ is the remaining dot product with $y$. At a scalar break two active terms have different slopes $`m\lt n`$. Indeed, near the height, all strictly inactive terms stay inactive by finiteness, and equal active slopes at one height give identical affine functions.

For each distinct break height choose **one** changing gate and such a pair. Charge it to the gate and its smaller slope $m$. If $`a\lt a'`$ and slopes $n$ and $r$ are active at those respective heights in the same gate, adding their two optimality inequalities gives

```math
(r-n)(a'-a)\ge 0.
```

Thus the lower of the two chosen slopes at the later height is at least $n$, strictly above $m$. The charge is injective into the $sB$ pairs of a physical gate and a lower slope below $B$. This counts even irrelevant bends. Inputs never bend, and fan-out copies the same function at every use. Neither regularity nor coverage was needed.

For a check with reuse take a price coordinate fixed at $`c\gt0`$, $`u=\max(a,0)`$, $`v=\max(a,c)`$, $`r=u+u`$ and $`w=\max(r,v)`$. Both $u$ and $r$ bend at zero. The wire $w$ equals $`\max(2a,c)`$ and bends at $c/2$ while $v$ bends at $c$. The repeated use and coincident changes introduce no extra height. Adding $`\max(u,u)`$ gives equality everywhere and still only one break on that wire.

## Verification and limits

[Layers.lean](Layers.lean) proves the strict bypass, tie and sum rules for arbitrary projected term relations with attained lower degrees. [Breaks.lean](Breaks.lean) proves that active slopes are ordered. It also proves that the union of heights with distinct active natural slopes across bounded affine families is finite and has size at most $sB$. The graph interpretation, convexification, selector face, surviving maximum and identification of scalar breaks are written proofs. The two controls are direct calculations. There is no end-to-end formalization or claim that polynomial size forces a polynomial coordinate cap.

Replay from the checkout root with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` built in the adjacent math checkout. The five axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`.

```sh
ticket="$PWD/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-check"
cd lean
export LEAN_PATH="$(python3 -c 'import os,pathlib; print(os.pathsep.join(map(str, sorted(pathlib.Path("../../math/.lake/packages").resolve().glob("*/.lake/build/lib/lean")))))')"
for file in Layers Breaks; do
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$ticket/$file.lean" || exit 1
done
```

**Attribution only.** The face operation has a monotone arithmetic antecedent in [Grochow, Mulmuley and Qiao, Theorem 16, Section 7.2](https://arxiv.org/pdf/1605.02815v1#page=27) (2016). Their restriction preserves size for a Newton face. Here exponents are formal slopes, product adds them and a positive sum takes their union. The scalar count is the degree bound for univariate max-plus roots, compare [Akian, Gaubert and Marchesini, Proposition 2](https://arxiv.org/pdf/1309.7319v2#page=5) (2013), where multiplicity is the active index span. The review checks physical sharing, the particular projection and the union across gates directly.

I compared the program and local indexes, semantic paper search and offline citation records (S2AG CS 2026-11-10, Crossref to arXiv 2026-07 and arXiv updates through 2026-12-29). The local history index reported staleness and citation coverage was sparse, including no match for the [ICALP DOI](https://doi.org/10.4230/LIPIcs.ICALP.2016.34). Locators refer to the linked preprints. Priority of the combined statements remains open.
