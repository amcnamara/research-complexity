# Two ways to force a rank increase

**Independent derivation for `sn-check-clip`.** I used the statement and the frozen tests before inspecting the pinned argument. I have worked on earlier questions about clips, matching and inversion budgets in this run. The separate comparison will identify overlap. This note is confined to the finite assertion.

Let $f$ be the given nonconstant increasing bit. Hence $`f(0)=0`$ and $`f(1^n)=1`$. Write $`H(x)=[|x|\ge p]`$. As in the question, $u$ pays for an ordinary circuit and $s$ pays jointly for the two positive clips, threshold and switched source. Costs below count physical gates in nonuniform DAGs with binary AND and OR and unary NOT, including input inversions. Wires, inputs, constants and fan-out are free. No input promise is available.

## One bit on the entire cube

Index the $m$ designated edges by $i$. Call two indices neighbors if some graph edge runs between their endpoints. Order the neighbors of each index once. There are at most $D$ of them. Use the prescribed parameters

```math
k=\left\lfloor\frac{n}{A\log_2 n}\right\rfloor,\qquad
l=\left\lceil\frac{4n}{k}\right\rceil,\qquad
N=mnk2^{Dl},\qquad Q(z)=[|z|\ge kp].
```

For sufficiently large $n$ the floor gives $`k\ge n/(2A\log_2 n)\ge 1`$. Each of $m$ blocks contains $`nk`$ cells $`c=(b,h)\in[n]\times[k]`$. A cell consists of $`2^{Dl}`$ independent raw slots, addressed by $D$ strings of $l$ bits.

**Addresses.** Fix binary linear maps $`R_c`$ from $n$ bits to $l$ bits such that any $k$ distinct cells determine the input. Choose all matrix entries by independent fair bits. For each nonzero message and set of $k$ cells the probability of zero in all selected rows is $`2^{-kl}`$. The probability of any failure is at most

```math
2^n\binom{nk}{k}2^{-kl}
\le 2^{n+2k\log_2 n-kl}
\le 2^{(-3+2/A)n}\lt 1.
```

Fix a linear left inverse for each such set, defined on every string of $`kl`$ bits. These choices are nonuniform. Their evaluations are charged below.

For fixed neighboring words $`(y_j)_{j\text{ neighboring }i}`$, the encoding $`C_i(x;y)`$ uses only block $i$. In cell $`(b,h)`$ wire $`x_b`$ into the slot with neighbor chunks $`R_c(y_j)`$, padding unused chunks with zero. Set everything else to zero. Its weight is $`k|x|`$. The addresses depend on the neighbors, never on the varying input $x$.

**Two readouts per block.** A cell is live when the OR of its slots is one. Let $`d_{ib}`$ be the AND of the $k$ live indicators for bit $b$ in block $i$, and $`e_{ib}`$ their OR. Thus $`d_i\le e_i`$. A block is active if it contains a live cell. Form positive circuits

```math
W= Q\lor\bigvee_i (f\lor H)(d_i),\qquad
V= Q\land P,\qquad
g= V\lor(W\land\neg Q).
```

Here $P$ is the OR of the following tests.

1. Some cell has at least two occupied slots, at least three blocks are active, or two active blocks are nonneighbors.
2. Some block satisfies $`(f\land H)(e_i)`$.
3. For each ordered neighboring pair with target $i$ and supplier $j$, try every $k$-set of cells in $j$. Require block $i$ active and all chosen cells live. Read the chunks for $i$ from those cells and apply the fixed left inverse, obtaining $y$. Test

```math
f(y)\ \lor\ \bigvee_{b=1}^n(d_{ib}\land\neg y_b).
```

For the third test produce two wires per chunk bit. For value zero or one use the OR of the slots labeled with that value. On a singly occupied cell these are complementary. Evaluate the inverse and the ordinary circuit on pairs of wires. XOR can use the OR of the two unequal cases and its other wire the OR of the equal cases. For AND and OR use the original gate on true wires and the dual gate on false wires. NOT just exchanges wires. The false wire of a decoded bit gives the second term in the display. On a nonlive cell or one with collisions the same positive gates are defined, even if the wires lose this interpretation. This specifies $P$ on every input.

**Why the switch preserves order.** The identities $`g\lor Q=W`$ and $`g\land Q=V`$ hold on the whole cube since $`V\le Q\le W`$. Each side of the split is increasing. Below the split $`k|d_i|\le |z|\lt kp`$, so acceptance requires $`f(d_i)=1`$ for some $i$. At any larger word above or at the split this persists and block $i$ is active. Assume the first test has failed. If there are fewer than $k$ occupied slots outside $i$, block $i$ has more than $`k(p-1)`$ occupied slots in distinct cells. Hence $`|e_i|\ge p`$ and the second test passes. Otherwise exactly one neighboring block supplies at least $k$ live cells. Any $k$ of them decode to some word $y$, even if the addresses were inconsistent. If $`d_i\le y`$ then $`f(y)=1`$. In every other case some mismatch passes the third test. This proves monotonicity, including the tie and the two endpoint splits.

**Price.** Use different copies of the given positive circuits on $`d_i`$ and $`e_i`$, allowing lost sharing at factor two. Pay $`O(m(s+1))`$. Slot ORs, pair tests for collisions, support tests and their reductions are polynomial in $`m+n`$ since $`l\le 8A\log_2 n+1`$ and $A,D$ are fixed. A table of prefix weight comparisons through $`kp`$ costs at most $`2N^2`$ binary gates by updating each entry with one AND and one OR. In each of at most $`mD\binom{nk}{k}`$ decoder tests, direct row parities cost $`O(nkl)`$, the paired circuit costs $`O(u+1)`$, and wire extraction, gating, comparisons and the final reduction take polynomial overhead. The switch uses one NOT and two binary gates. Thus the joint price is bounded by

```math
O(m(s+1))+(m+n)^{O_{A,D}(1)}(u+1)\binom{nk}{k}^{2}.
```

Even indexing by one subset suffices here. The replacement by the square uses only that the coefficient is at least one. The number of graph vertices outside designated edges does not enter this construction.

## Graph restrictions

On a single encoded block the readouts coincide with the data and the third test cannot fire. Thus $`g(C_i(x;y))=f(x)`$ and $`V(C_i(x;y))\le f(x)`$. Both outputs vanish at zero. If $`w_i,w_j`$ are false inputs on neighboring blocks and each gives the other its correct address chunks, their union is rejected. Below the split this follows from the lower readouts. At or above it the first two tests fail and every enabled decoding recovers exactly the false target with no mismatch. If one is zero, use the single-block observation. Their intersection is zero.

Recall the single output

```math
T=\bigvee_{uv\text{ edge}}\left(V(x_u\lor x_v)\lor g(x_u\land x_v)\right).
```

Fix a false word $`w_i`$ per designated edge, including unmarked ones. Use all of them as address data. On a public word put $`C_i(w_i;w)`$ on **both** endpoints of a marked edge and zero elsewhere. For the fixed sample this is a wiring of uncomplemented public bits and constants, including repeated marks. The output is zero for every public word. Each edge sees a false single block, two compatible blocks, or zeros.

For a partial assignment of this kind with zero output, insert a new edge disjoint from the active edges and with no cross edge to them. Put the same $`C_i(x;y)`$ with fixed addresses at its two endpoints. Varying $x$ realizes exactly $`f(x)`$ on $T$. The new edge gives $`f(x)`$, all edges between old vertices retain their values and edges to empty vertices give at most $`f(x)`$. This operation can be repeated after any false insertion on an induced matching isolated from the old edges. It works for undesignated edges as well, even using block one and constant addresses repeatedly. For those repetitions the only interaction between inserted words and other nonzero words is on the inserted edge itself.

## The price of changing the rank

Let $`t=S_q(T)`$. Take any optimal exact DAG with $`j\le q`$ actual NOTs, in any topological order. Read their **inputs** in that order as a binary integer $R$, most significant first. It ranges from zero through $`2^j-1\le M`$, where $`q=\lceil\log_2(r+1)\rceil`$ and $`M=2^q-1`$. It is increasing. At the first difference between comparable inputs, earlier NOT outputs agree and the next test is positive after freezing those outputs.

For any fixed reference $h$ in range, positive circuits of size at most $t$ each compute

```math
[R\ge h],\qquad [R\gt h]\lor([R=h]\land T).
```

Replace each NOT output by the complement of the corresponding fixed reference bit. The exposed inputs of the NOTs and the exposed answer together use at most $`t-j`$ gates. For the first comparison start with constant one, for the second start with the exposed answer. Work back from the last test, taking OR with the accumulated value for a zero reference bit, AND for a one. This costs at most $j$ binary gates. At the first differing bit the exposed test is correct and decides the result, irrespective of later exposed tests. If all agree the exposed answer is exact. For references beyond the maximum use zero. The construction uses one frozen DAG per comparison, with no expansion into paths.

On any insertion above, denote the resulting input by $`\phi(x)`$ and set $`h=R(\phi(0))`$. Then $`R(\phi(x))\ge h`$. The second circuit after wiring accepts all true inputs of $f$. On false inputs it accepts exactly when the rank strictly increases.

**One common distribution.** Suppose $`S_0(f)\gt 2(n+1)L_+(t+1)`$. Start with all false inputs. Repeatedly choose any positive circuit of size at most $t$ accepting all true inputs and rejecting at least a $`1/(2L_+)`$ fraction of the remaining false inputs. Retain only the accepted ones. Emptying the set within $`2(n+1)L_+`$ steps would give an exact conjunction of at most that many circuits, contradicting the price assumption even after paying one combining gate per circuit. That many steps would leave at most

```math
2^n\left(1-\frac{1}{2L_+}\right)^{2(n+1)L_+}
\le 2^n\exp(-(n+1))\lt 1
```

survivors. Hence the procedure stops with a nonempty set $Z$ on which **every** eligible circuit has rejection probability less than $`1/(2L_+)`$ under the uniform measure. This single measure works for every insertion, including a choice made after past values have been exposed.

**Yes words.** Draw all $`w_i`$ independently from $Z$. For a fixed yes word choose $`L_+`$ induced marked edges before sampling. Reveal all samples outside this matching first, without placing their codes. None of the chosen edges are neighbors of one another, so their addresses are now fixed. Starting from zero, insert the chosen codes successively, revealing each new sample only at that step. Conditional on the history, the insertion comparison is fixed and the next sample is still uniform. The probability of any failure to raise the rank is at most $`L_+/(2L_+)=1/2`$ by the union bound. The full public wiring dominates this chain's endpoint, since the remaining codes are placed on other vertices. Its rank reaches $`L_+`$ with probability at least one half.

**No words.** For every fixed draw, start at the full public wiring. Use the promised $`L_-`$ induced edges isolated from all marked edges, in succession. At each insertion some member of $Z$ raises the rank and still gives output zero. Because ranks are integers bounded by $M$, the original public rank is at most $`M-L_-\lt L_+`$. This is where the strict sum matters. At equality the two rank bounds permit the same value $`L_+`$. This observation gives no conclusion about alternative proofs at equality.

**Separation.** For each fixed sample the first comparison at $`h=L_+`$ on public wiring costs at most $t$ and has no false positives on the no set. OR together $`a+1`$ independent copies. The probability of missing any yes word is at most $`2^a2^{-(a+1)}=1/2`$. Fix successful samples. Their positive separator costs at most $`(a+1)(t+1)`$, sufficient even with the requested factor two. If the initial price assumption fails the first term already holds. In either case

```math
S_q(T)+1\ge\space
\min\left\{\frac{S_0(f)}{2(n+1)L_+},\frac{B}{2(a+1)}\right\}.
```

This argument imposes no internal wiring on a competing DAG. The choices of samples and order of exposure serve only to prove that a separator exists.

## Checked part

[Rank.lean](Rank.lean) models a transcript as a tree of predicates with one branch per NOT input value. The tests and exposed leaves are increasing at each fixed prefix. `bounded`, `correct`, `frozen`, `cut`, `monotone` and `raiseOrAnswer` prove the bound, comparison identities, positivity and the insertion identity. `strictGap` proves the final integer separation from the two inequalities. These declarations range over every finite depth. The interpretation by a DAG, physical price, clip construction, graph restrictions and selection arguments above are by hand. The tree is for semantics only.

Run from the repository root using the pinned toolchain.

```sh
dir="$PWD/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-clip"
export PATH="$HOME/.elan/bin:$PATH"
cd lean
lean -t0 -DwarningAsError=true -j 2 --root="$dir" "$dir/Rank.lean"
```

The axiom reports contain at most `propext`, `Classical.choice` and `Quot.sound`. The positivity proof `frozen` uses none.
