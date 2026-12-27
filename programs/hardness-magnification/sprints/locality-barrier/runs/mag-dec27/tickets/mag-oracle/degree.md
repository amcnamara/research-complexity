# How much degree must cross a decision cut?

**Locality · candidate, hand proof.** A test based on the real multilinear degree of products of wire values already spends nearly its entire budget before a narrow cut of an exact sparse decision. It also works with arbitrary local gates. Its sharp price for a group of outputs depends on their **joint** products. Even the actual decision can force nearly the largest possible price for a single group.

## One charge under shared use

For a list $G$ of Boolean functions on a common cube write $`G_J=\prod_{j\in J}G_j`$ and define

```math
D(G)=\max_{J\subseteq [m]}\big(\deg G_J-|J|\big),\qquad m=|G|.
```

Use the unique real multilinear polynomial on the cube, with degree zero for zero and the empty product equal to one. Repeated variables reduce by $`x^2=x`$. Uniqueness and existence follow by splitting on the last bit and interpolating between the two restrictions.

This is the **exact** largest increase of degree under substitution into any Boolean test $h$ on the $m$ outputs. Expand $h$ into monomials. Each substituted term has degree at most $`\deg h+D(G)`$. Taking the product test on a maximizing set gives equality. Thus

```math
D(F\circ G)\le D(F)+D(G).
```

The claim allows repeated wires and impossible combinations of values. If only a subset of states is reachable, an upper bound may use any total extension of the local operation that agrees there.

Let $S$ list all available signals. A step appends an arbitrary tuple $G$ evaluated on a list of $r$ pins from $S$, with fan-out free. In a product selecting $i$ old and $j$ new signals, expand the product of the $j$ outputs **together** in the formal pins. Each monomial uses at most $`j+D(G)`$ pins. After substitution, the old factors and those pins form a product of at most $`i+j+D(G)`$ old signals. Hence

```math
D\big(S,G(\mathrm{pins}(S))\big)-D(S)\le D(G)\le \max(0,r-1).
\qquad (1)
```

The left inequality is sharp starting with distinct raw pins and taking only new outputs. Constants in the pin list may be fixed before this calculation. Projection and deletion cannot increase $D$. Raw inputs start at zero. A constant or NOT has price zero and an AND or OR has price one, so the sum of ordinary prices is at most the De Morgan gate count. This charges each physical gate once even in a directed acyclic graph with unrestricted reuse. Grouping is legitimate for parallel outputs with one common list of available pins. It grants no discount on their **number of calls or physical wires**.

The first failure of a unit price for one arbitrary output is ternary conjunction, for which $D=2$. No unary or binary example works, even with many outputs on the same two pins. For the two-bit map $`(xy,zt)`$ the largest individual excess is one but $D=2$. For $`(xy,xz)`$ both individual excesses are one but $D=1$. Thus neither the maximum nor the sum of individual prices always gives the sharp joint price. On disjoint variable sets the product degrees add, since a product of nonzero leading terms in disjoint variables stays nonzero.

## A cut bound for any exact representation

Let $f$ on $N$ bits have between one and $`2^H`$ accepting words. A nonzero multilinear polynomial of degree $d$ is nonzero on at least $`2^{N-d}`$ inputs. Fix everything outside a degree-$d$ monomial. Its coefficient survives every fixing by maximality, so there is at least one nonzero evaluation for each fixing. Consequently $`\deg f\ge N-H`$.

Suppose $`f=h(M)`$ for $m$ messages produced in a prefix of the computation. Count every bypass into the remaining computation in $M$, including raw inputs. The decoder can be arbitrary. If $P$ is the sum of (1)'s local prices in that prefix, then

```math
N-H-m\le \deg f-m\le D(M)\le P.
\qquad (2)
```

For a single output, this method yields at least $`N-H-1`$ and at most $`N-1`$ when $`N\ge1`$. At a cut of width $m$ the remaining increase of the potential on **all available signals** is at most $`H+m-1`$. This is a ceiling on the potential, independent of how much work the decoder actually performs. Adding lower bounds from successive cuts would charge the same work repeatedly.

## A block chosen after the circuit is designed

Let $B$ be any set of input positions having more than $H$ pairwise disjoint images under permutations preserving $f$. Some top-degree monomial of $f$ contains every variable of $B$. Indeed a top monomial misses at most $H$ positions. At least one image of $B$ avoids all misses, and applying the inverse permutation preserves the nonzero coefficient by uniqueness.

Write $x$ for the bits in $B$ and $z$ for all other bits. The coefficient of $`\prod_{i\in B}x_i`$ is a nonzero multilinear polynomial in $z$. Fix $`z=z_*`$ where it is nonzero. For **every** factorization

```math
f(x,z)=h(M(x,z),z),\qquad |M|=m,
```

some product of the specialized messages has full degree $`b=|B|`$ in $x$. Otherwise the expansion of the specialized decoder could not have degree $b$. In particular

```math
D(M(\cdot,z_*))\ge b-m.
\qquad (3)
```

Equivalently, for this fixing, some message value has different preimage counts on even and odd $x$. The full coefficient of a Boolean function on $b$ bits is its alternating sum, up to sign, by taking a difference in every variable. Fiber indicators span all tests on messages, as do products of bits. The same full-degree conclusion follows for an isolated block encoder without specializing it.

Two limits matter. For $f$ the conjunction of all bits, let $M$ be the single bit $f$ itself. Setting one outside bit to zero erases the degree, although the conclusion holds for the all-ones outside word. Also, conjunction omitting a distinguished bit has two accepting inputs. That singleton block has just one image under decision symmetries and can be ignored. These controls refute universal fixing and removal of the orbit hypothesis from this general sparse argument. Charges for different blocks can only be added on disjoint physical work.

## The exact slice

Take $`n\ge1`$, $`s=n^2`$, $`N=2^n`$. The input is a complete truth table and $f$ is one if its represented function has De Morgan size at most $s$. Constants and negations cost one gate each, as do binary AND and OR. Raw inputs and output designations are free. The zero table is accepted. We may take

```math
H=\left\lceil\log_2\left((s+1)(n+s)\big(5(n+s)^2\big)^s\right)\right\rceil.
```

A description specifies the gate count, one output wire, and at most $s$ choices of one of five operations with two padded predecessor indices. This deliberately overcounts. Thus $`H=O(n^2\log(n+1))`$. The cost of this description is distinct from the size of the decision circuit.

A block of rows with a fixed length-$p$ prefix of Hamming weight $j$ has $`b=2^{n-p}`$ positions. Permuting the first $p$ variables of the **represented** function gives $`\binom{p}{j}`$ disjoint images. These permutations preserve the exact threshold by relabeling input wires in either direction. Therefore (3) applies separately to **every** such block with $`\binom{p}{j}>H`$, even for messages that mix rows on both sides. For $`p=n-O(\log n)`$ and large $n$, this includes $`3\le j\le p-3`$ since $`\binom p3>H`$. No symmetry of the deciding circuit is required.

An ordinary prefix conveying all dependence on such a block through $m$ bits needs at least $`b-m`$ binary gates, by (1) after fixing $z$. A single group of oracle outputs on the block can incur this same degree cost. This is a local limitation of the test. It does not give a superlinear decision lower bound or require a circuit to expose a particular cut.

## Scope and attribution

The gate convention and target use the indexed [CSLib circuit](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Circuit/Basic.lean#L46), [Boolean basis](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Circuit/Boolean/Basic.lean#L27) and [yes set](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Computability/MCSP/Basic.lean#L202). Source inspection only. The motivation is the [locality test of Chen et al., Definition 11](https://arxiv.org/pdf/1911.08297v1#page=13). [Pich](https://arxiv.org/abs/2212.09285) studies localization of the approximation method. Here the degree is exact and the bounds are derived directly. Sparsity, polynomial support bounds and products of coordinates are existing tools. No priority or improvement over sparse circuit lower bounds is claimed.
