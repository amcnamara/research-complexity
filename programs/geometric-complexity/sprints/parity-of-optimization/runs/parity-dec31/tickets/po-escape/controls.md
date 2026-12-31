# Tripling destroys uniqueness in the expansion

**ESCAPE · signed · structural failure test.** A proposed way to recover the [brief's](../../../../SPRINT.md) missing size bound is to extract a large Sidon subset inside the formal expansion of **every** parity graph. Two more additions eliminate even a two-element witness. This obstruction survives the full price requirement. It does not bound the cost of the best redesigned graph.

## The exact premise that fails

At a price input or zero take the singleton exponent set. At each addition take the set sum, and at each maximum take union. The resulting formal set $A$ contains all vertices of the output polytope, possibly with many other terms. This definition takes all independent choices in a sum even when the two wires coincide. Only simultaneous winners at one price can give a winning sum there.

[Jukna, supplement to Chapter 2, section 2.4, Theorem A](https://web.vu.lt/mif/s.jukna/tropical/sidon-inside.html) gives the lower bound $`|B|/2`$ on binary union and set-sum gates for $`B\subseteq A`$ of size at least two if

```math
 a,b\in B,\quad c,d\in A,\quad a+b=c+d
 \quad\Longrightarrow\quad \{c,d\}=\{a,b\}.
```

Doubles count. Compare [Jukna's original paper](https://doi.org/10.1137/16M1064738) and [report TR16-123, section on Sidon sets](https://eccc.weizmann.ac.il/report/2016/123/download/). Unique differences of distinct *vertex residues* in the brief do not imply this hypothesis.

**Test.** For any output $F$ with formal set $A$ and hull $P$, append $`F+F`$ and $`(F+F)+F`$ using fan-out. The value triples. Thus every signed integer parity, including at ties, is preserved. The hull becomes $3P$ with the same normal fan, the same vertex labels modulo two and tripled edge lengths. Even the unrestricted summand condition is preserved since $`P=C_n+2Q`$ implies $`3P=C_n+2(Q+P)`$.

The new formal set is $`T=A+A+A`$. If $B$ is Sidon inside $T$ then **$`|B|\le1`$**.

1. Take $`u=a+b+c\in B`$ with $`a,b,c\in A`$. The equality $`u+u=(2a+c)+(2b+c)`$ forces $a=b$. Permuting the roles forces $a=b=c$.
2. For two distinct members $3a,3b$, both $`2a+b`$ and $`a+2b`$ belong to $T$. Their sum is $`3a+3b`$, and neither is one of the original members. In the lattice they lie strictly between the endpoints. These alternatives can be invisible even when both endpoints are vertices.

This targets an inference for the supplied expansion. It leaves room for a proof that first **pays for** a change of representation, or a bound that uses the placement of the visible terms. The two added gates here are easy to remove. This example does not show that removing general invisible terms is expensive.

## Three controls and their limits

* In the brief's even box $`\sum_i\max(0,w_i,2w_i)`$, the formal set is $`\{0,1,2\}^D`$. Its residues cover the whole binary cube. Every term with a 1 is a midpoint in some coordinate. Every vertex is even. Thus adding the box supplies every formal residue over any fixed old term while leaving the parity of the support value unchanged. It supplies no new vertex labels.
* In $`\max(w_1,\sum_{i=2}^D\max(0,w_i))`$, sign choices on the last coordinates and a tie at their positive sum expose the segment from $e_1$ to $`(0,b)`$ for every binary $b$. The $`2^{D-1}`$ directions at the final maximum form a star on these endpoints. This alone misses the complete incidence requirement.
* For the same complete bipartite graph $`K_{n,n}`$, [Hertrich and Stargalla v2, Theorem 1.1, p. 3](https://arxiv.org/pdf/2607.11540v2#page=3) charge exponentially many additions for **exact** Birkhoff support even allowing positive scalar multiplications. [Kolman, Koreček and Tiwary v1, Corollary 1.3, pp. 4–5](https://arxiv.org/pdf/2612.21167v1#page=4) give polynomial signed circuit size for the tropical permanent. Conditional on the latter preprint, the [published pair identities](../../../../TRANSFER.md#1-the-two-algorithmic-implications) give polynomial **parity** size there. Thus a general exact-to-parity lower-bound transfer would fail under these inputs. This comparison alone does not give the requested labels. On four positions the identity and the simultaneous swaps $`(12)(34)`$ have the same sum of permutation matrices as the two separate swaps. The common midpoint precludes adjacency for the first pair. Appending fixed positions preserves the collision.

## Evidence and attribution

The controls and the pair identities come from the linked brief and transfer note at `c691460ccd4b460f8770211cf61912e67aab2ca0`. The triple-sum deduction above is elementary and uses no compiler or matching result. Attribution for the inside condition belongs to Jukna's supplement. Priority for the application remains open.

[Triple.lean](Triple.lean) proves the subsingleton claim for any additive commutative group from the inside hypothesis, with only `propext` reported. The circuit interpretation and control comparisons are hand arguments. [controls.py](controls.py) checks all 255 nonempty subsets of the binary three-cube, all 128 formal residues and 128 even vertices of the seven-coordinate box, 64 star directions and the four-position collision. These are finite checks.

From the repository root, using Lean 4.19.0 and the built sibling Mathlib packages, run

```sh
set -e
d="$PWD/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-escape"
python3 -B "$d/controls.py"
node graph/github_math.cjs "$d/controls.md"
export LEAN_PATH="$(python3 -c 'import os,pathlib; print(os.pathsep.join(str(p.resolve()) for p in pathlib.Path("../math/.lake/packages").glob("*/.lake/build/lib/lean")))')"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$d/Triple.lean")
```
