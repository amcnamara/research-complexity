# Rounding products of coefficients at degree twice the input degree minus one

**Claim for `binary`.** Suppose the same CNF has an integer identity with $k$ terms and a rational identity with $l$ terms of total absolute mass $R$, both of degree at most $`d\ge 1`$. The supports may be disjoint, and the integer coefficients and rational denominators can be arbitrarily large. There is an integer identity of degree at most $2d-1$ with mass at most

```math
2R+2^{d+2} k l.
```

Thus for logarithmic degree, polynomial list lengths and polynomial rational mass, the limiting degree factor is at most two. In particular this conclusion applies **without any separate support promise** when the input clauses all have exactly $d$ distinct literals and both proofs have degree $d$. If there are $M$ clauses then $`k,l\le M`$ after merging and $`2^d\le M`$ by counting falsified assignments. The upper bound is then $`2R+4M^3`$. The two given identities imply unsatisfiability, so the counting argument applies. We discuss variable width and formal side terms below.

The convention is [the program ledger](../../../../../../STRATEGY.md). Each column is a clause violation times any conjunction of literals, including the empty conjunction. Degree counts the full term. Work pointwise on Boolean assignments and require equality to one. Remove contradictory products, collapse repetitions, merge equal cubes and keep a source for each. Coefficients may have either sign. Use no new variables or inference rules.

## Remove just the top degree inside each list

Use the ordinary multilinear representation, expanding a negative literal as $1-x$. It is unique by evaluation on the Boolean cube, or by successive affine interpolation. A cube of width $d$ on variable set $S$ contributes just one degree-$`d`$ monomial, with sign $`\sigma=(-1)^a`$ for $a$ negative literals. No other variable set contributes to this monomial.

Separately in each list, group width-$`d`$ terms by $S$ and choose a pivot cube $`U_0`$ in each group. For every other cube $U$ in the group use the signed pair

```math
G=U-\sigma(U)\sigma(U_0)U_0
```

with the old coefficient of $U$. The pivot coefficient is recovered exactly because that degree-$`d`$ monomial must cancel in the given identity. Keep each smaller cube by itself. In this way write

```math
\sum_i w_i G_i=1,\qquad \sum_j r_j H_j=1.
```

Here $`w_i`$ are integers, $`r_j`$ are rational and $`\sum_j |r_j|\le R`$. Each $`G_i,H_j`$ still has a signed realization on at most two original cubes of width at most $d$. As an ordinary multilinear polynomial it has degree at most $d-1$ and sum of absolute coefficients at most $`2^{d+1}`$. We will use **both** representations of each group. No assumption about dependencies between groups is needed.

## A rectangular correction

Set $`n_{ij}`$ to a nearest integer to $`w_i r_j`$, breaking ties either way. Compute the following as ordinary multilinear polynomials with integer coefficients.

```math
T_i=w_i-\sum_j n_{ij} H_j,\qquad S_j=\sum_i n_{ij} G_i .
```

Use the signed cube realizations for the outside factors in

```math
\sum_i G_i T_i+\sum_j H_j S_j=1.
```

Indeed the terms with $`n_{ij}G_iH_j`$ cancel in pairs. The remaining sum is the binary identity. To print the proof, first collect **all** ordinary coefficients within each multiplier. Print each nonzero monomial as extra positive literals on each outside cube with the indicated sign. Collapse duplicates and drop conflicts. Every printed term has an original source, and uses at most $d+(d-1)$ literals.

Why can these large intermediate products cancel at small cost? With $`\epsilon_{ij}=w_i r_j-n_{ij}`$ the same multipliers satisfy

```math
T_i=\sum_j\epsilon_{ij} H_j,\qquad
S_j=r_j-\sum_i\epsilon_{ij}G_i.
```

These are coefficient identities by uniqueness. In the sum of absolute ordinary coefficients, the first list costs at most $`2^d k l`$, and the second at most $`R+2^d k l`$ since $`|\epsilon_{ij}|\le 1/2`$. Paying at most two outside cubes per multiplier gives the claim. This is a conversion using both input lists. The procedure neither locates the rational list nor checks its size by solving for coefficients.

### Costs and scope

* There are at most $`2k+2^{d+3}kl`$ printed terms before coincident columns are merged, because each expanded group has at most $`2^{d+1}`$ monomials. Each merged coefficient is bounded in magnitude by the mass bound. If the CNF has $n$ variables, storing a term costs $`O(d\log(2+n)+\log(2+M))`$ bits for literals and source in addition to the binary coefficient. A signed unit list costs one such entry per unit of mass.
* Let $B$ be the maximum bit length of an input integer, numerator or denominator. Rounding a single product uses integer multiplication and division on $O(B+1)$ bits. Even before cancellation the multiplier entries need only $`O(B+d+\log(2+kl))`$ bits. Generate and sort the $`O(k+l+2^d kl)`$ contributions deterministically. Bit time is polynomial in the explicit input size and $`2^d`$, plus the cost of printing unit copies if requested. In particular no common denominator or iteration up to $`|w_i|`$ is required.
* In the homogeneous case the existence implication also works for a mass bound on an unspecified rational witness. All degree-$`d`$ violation columns are then bare clauses. For mixed widths an arbitrary polynomial-mass rational identity may contain many tiny terms. Our theorem charges $l$ explicitly. For superlogarithmic degree the expansion factor must also be charged.
* Formal twin identities can first be evaluated pointwise, ignoring Boolean and complement side terms that vanish. For the reverse direction each printed cube of width $D$ can be converted using $1-x$ for barred literals, retaining the complementary axiom times the other factors as side terms. The expansion tree uses at most $`2^D-1`$ such terms, each still of degree at most $D$. The unbarred multilinear equality is formal by uniqueness. Thus a factor of at most $`2^{2d-1}`$ in mass and unmerged coefficient bits suffices if all side terms are charged. This is still polynomial in the homogeneous regime.

## Why enlarging three blocks alone cannot improve five thirds

Take **any** CNF of width exactly three on sign variables, and give each sign its own disjoint block of $b$ bits and a nonconstant Boolean function of that block. Replace each violation by the list of all width-$`3b`$ raw assignments to its three blocks that realize the violation. Suppose the raw CNF admits both proofs at $3b$ with polynomial binary size and polynomial rational mass.

Fix one representative raw word for each possible output of each block. Restrict to these representatives. A raw clause becomes a sign clause or zero, and both identities descend to degree three without increasing either mass. Merging preserves integrality and adds at most a logarithm of the list length to the maximum bit length. This works even if the raw proofs were chosen independently of the substitution.

Apply the rectangular correction to the sign identities. Expand the resulting width-at-most-five cubes to raw words, using at most $`2^{5b}`$ copies each and degree at most $5b$. Each expanded term extends a raw source. If there are $M$ raw clauses this multiplier is polynomial, since $`2^{3b}\le M`$. Given explicit truth tables or polynomial-time evaluation of the block functions, enumeration is also polynomial in the proof and CNF input lengths. The existence bound requires only the functions and the stated expansion.

[ge-unary-slack](../ge-unary-slack/slack.md) at `7ecc2adcd8ff03f46f084bff0221a49a722d7da4` attains this ceiling, including the case $b=1$. Replacing parity by more elaborate independent block functions cannot raise the ratio on this class. A different use of local variables is needed to exceed it.

## Checks and comparison

[Ratio.lean](Ratio.lean) proves `UnaryRatio.correction` for arbitrary integer entries at each assignment, and `UnaryRatio.roundingCost` for an arbitrary finite coefficient list. Apply the latter with the target $`w_i`$ times the constant polynomial in each row, and $`r_j`$ times that polynomial in each column. Both declarations use `propext`, `Classical.choice` and `Quot.sound`. The pivot construction, degree accounting, support reduction and lifting are hand proofs.

[rounding.py](rounding.py) implements the conversion with exact integers and fractions. It checks both input identities and the complete output by multilinear expansion. Controls use the published [three-sign example](../ge-unary-slack/check.py) at the revision above, same and disjoint supports, binary coefficients up to 304 bits and rational denominators up to 513 bits. The three-stage disjoint example gives degree five and mass 4,676. There are also width-one, smaller-than-budget and half-integer tests. Run here with the pinned Lean 4.19 environment.

```sh
python3 -B rounding.py
file="$PWD/Ratio.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

* [Göös et al., v3, §2.5 question 3 and Appendix A Theorem 16](https://arxiv.org/pdf/2205.02168v3) compare unary and binary Nullstellensatz and bound integer coefficients with degree fixed. Our conversion uses an additional small rational identity and increases degree. It does not provide an unrestricted simulation.
* [Braulov, Filmus and Smal, v1, Theorems 3.4 and 4.1](https://arxiv.org/pdf/2612.37676v1) relate weighted and signed hitting to these systems. Their unrestricted strictness edge attributed to Cavalar et al. by personal communication is not used. Signed fractional size alone does not supply the mass estimate used here.
* The earlier [column-order criterion](../ge-unary/conversion.md) at `687def1de032af7963a4922f810d037e20fb9f50` rounds given short dependencies without increasing degree. Here the two identities themselves give the cancelling moves via products. Searches of the shared index, semantic retrieval with lexical fallback on stale vectors, academic snapshot and web used unary and integer Nullstellensatz, weighted hitting, parity substitution, coefficient rounding and proof size. Citation checks include the arXiv, FOCS and JACM records of the benchmark. The academic snapshot includes S2AG CS through 2026-11-10 and arXiv updates through 2026-12-25, with incomplete recent citations. These are original deductions in this investigation. Priority is unresolved.
