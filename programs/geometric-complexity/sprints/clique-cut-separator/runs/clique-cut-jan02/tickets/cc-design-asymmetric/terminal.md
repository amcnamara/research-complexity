# When one directed entry makes the root terminal sufficient

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidates · [guard](guard.md) · [local projection](projection.md) · [finite checks](terminal.py)

The [simulation](simulation.md) converts whole proofs. This stronger comparison **eliminates every transition** under either of two additional restrictions, even if the original method can stop at the root on an arbitrary set of inputs.

Assume there is a standalone root test $T_R$ on the enlarged input, sound whenever it accepts and accepting every genuine input on which the method stops before its first update. Count its full implementation. On each other genuine input require a directed expansion as in the simulation. It may use any number of splits and arbitrary sound later terminals. If several proofs are available, it suffices to impose the entry condition below on the chosen expansions that cover the genuine inputs missed by $T_R$.

Fix distinct test indices $a,b,c$ as specified below. Observe just the question of vanishing of **one pair** in the pooled child of the physical guard,

```math
                   V=Z^g_{x_a,c_{bc}} .                                \qquad (1)
```

No values are required on unexpanded inputs. A common low-degree numeric zero test for (1) or a common procedure reading few pair fields to decide its zero status suffices for the corresponding comparison. All other computations in the directed proof may be arbitrary. Neither condition is automatic. A test requiring the original proof to determine whether to use a particular formula must charge that choice.

## Keeping an arbitrary old input throughout

Start with $r$ slots and any nonzero nonnegative old array $Y$. Adjoin an independent test block with $u$ slots on $3u$ labels and a nonzero genuine integer array $L$. Both blocks live on disjoint labels. For an array $P$ write $A(P)$ for twice its edge sum and $`D_i(P)`$ for its incident sum at $i$. Put $A=A(Y)$ and $B=A(L)$. Use the following input of size $s=r+u$ **before** applying the guard.

| Pair | Integer mass |
|---|---|
| Two original labels | $`r(r-1)Y_{ij}B`$ |
| Two test labels | $`u(u-1)L_{ij}A`$ |
| One in each | $`ru D_i(Y)D_j(L)`$ |

Its total mask mass is $AB$. On genuine data this is the product law. Normalized means and pairs inside each block are unchanged, so every old cut loss is preserved. Apply [the guard](guard.md) to this array, using physical size

```math
                  R=3\binom{3s}2+2s+1.
```

All changes of labels, guard positions and padding are fixed. Use the stated cleared unsigned fields with zero second half. A failed entry or cell check rejects that test. For genuine inputs all tests generate genuine guarded arrays. If the old input is forbidden by a strict cut, each generated array retains that cut in its ordered copy. The original two-field decoding, negative entries and zero are handled before all tests. No behavior on free old inputs is prescribed.

Whenever the physical method expands, (1) is an entry of a **safe symmetric first transition on the product**. Indeed, the projected guard pieces have (3) of [the local proof](projection.md#why-orientations-agree). Even a terminal immediately after the guard supplies the pivot cut implication. Their mixture recovers the given product state and a symmetric triple, with (1) as the entry by linearity. Cuts supported in the test block can therefore force this one number independently of the old law.

## A numeric zero test

Let $u\ge6$ and $`K=\binom{3u-3}{u-3}`$. Suppose one real polynomial of degree at most $D$ in the **numeric** physical fields is zero exactly when (1) is zero on the required expansions. A rational entry defined there qualifies via its numerator. Allow also a polynomial chosen separately for each fixed old input, provided it works across the test block. Assume $`8D\le K`$.

For a fixed genuine old $Y$, pulling the polynomial back to test variables $L$ gives a polynomial $Q$ of degree at most $2D$. The product array is linear in $L$ and its twice-edge-sum is $`s(s-1)AB`$. Every physical field after clearing is at most quadratic in those linear quantities. In particular the independent copy requires just one product of two moments and the specified clearing cancels both denominators. A bit-level rule can evade this argument.

Use a fixed pure test mask containing $a,b,c$. If $Q$ is identically zero, the method must stop at the root there. In fact a symmetric update on this product would have (1) equal to one. Each of the three labels is compulsory and the other two remain compulsory upon the first reveal. Their pair is one by the full singleton group identity (1) of the local proof.

Now suppose $Q$ is nonzero. Use all test-block cuts $S$ with $`|S|=u`$ containing $a,b,c$. There are $K$ choices. The homogeneous loss form

```math
 F_S(L)=A(L)/(u(u-1))-\sum_{i\in S}D_i(L)/(u-1)+L(E(S))
```

has kernel spanned by the test masks meeting $S$ once or twice. These linear forms are pairwise nonproportional. See the [tight-span proof](../cc-design/rows.md#tight-cuts-span-hyperplanes) at `1a09b51e203c6ab2dd6a100083a513243bec9937` with cut size equal to mask size. Choose a basis of such masks for each kernel. Form the sum of its edge indicators with independent integer weights from one through $K$. The entire box consists of genuine nonzero inputs. Every expansion on it has (1) equal to zero, since a hit of $a$ at the tied cut would otherwise leave a positive internal pair on $b,c$ in the reinserted loss.

At most $2D$ of the kernels can carry an identically zero restriction of $Q$, since each such form divides it. For each other kernel the polynomial in the basis coordinates is nonzero. Its zero fraction on the box is at most $`2D/K`$. To see the bound for degree $e$, expand in the last variable with highest exponent $j$. The leading coefficient has degree at most $e-j$, so induction gives at most $`(e-j)/K`$ exceptional fibers and there are at most $j$ roots on every other fiber. This includes constant polynomials. Choosing a uniform cut and then uniform weights gives

```math
 \Pr[\text{root test misses the input}]\le 4D/K\le 1/2 .
```

Indeed missing the input requires an expansion. The bound applies even if expansion is optional at other points.

Let $N$ count all old input bits. One fixed pure test and $N+1$ independent box tests therefore suffice for **one common list** for all genuine inputs. The pure test handles the identically zero restrictions, and a union bound over at most $`2^N`$ encodings shows that a good list exists. Fix it once. The resulting comparison is nonuniform and uses no randomness during recognition. With $u=r$, the condition allows $`D=2^{o(r)}`$, in particular any quasipolynomial degree in $R$. The proof pays for neither a polynomial identity oracle nor a per-input choice of test.

There is also a **uniform quasipolynomial** version when a quasipolynomial degree bound is supplied. Choose $u$ a sufficiently large fixed power of $`\lceil\log_2(r+2)\rceil`$ to have $`K\ge8D(R)`$, using $`K\ge 2^{u-3}`$ and $`R=O(r^2)`$. Use the entire list. It has at most

```math
                     1+K^{\binom{3u}{2}}=\exp(O(u^3))
```

entries. To generate bases enumerate at most $`2^{3u}`$ masks per cut and retain independent tight rows by rational elimination. Entries start binary and minors have $`O(u^2\log u)`$ bits by the determinant expansion, so fraction-free elimination or reduced determinant ratios suffice. Listing all weights and output fields has quasipolynomial total generation cost. No uniform polynomial construction of the shorter list is claimed.


## Adaptive observations instead of degree

Here a polynomial-size deterministic list suffices. Use $d=r$ for the pool size in this section and $u=5d+3$. Reuse [the hidden triangle](../cc-design-closure/switches.md#a-hidden-triangle) at `2ec7274ebc5c49314ebbf684a5f199d51f7b19bb` as the **test block itself**. The intervening positive embedding is unnecessary.

There are three binary groups and three pools of $d$ groups each with four options. Add $2d$ deterministic groups. They fit since $`6+12d+2d\le3u`$. Choose one group from each pool. With independent fair bits $U,V_0,W$ and a fixed flip $e$, the selected groups report respectively

```math
                      (U,V_0),\quad(V_0,W),\quad(W,U\oplus e).
```

The binary groups report the respective differences modulo two. Every unselected group in a pool uses its own independent fair bit and its sum modulo two with the pool's binary observation. The named $a,b,c$ are the three binary **zero** options. Test every selection and flip, a list of $`2d^3`$ tests.

**Forced readout.** Each test group is full. In the symmetric first transition on the product all internal and incompatible zeros persist. After conditioning on a member of a different group, full groups still have total mean one and satisfy the outside identity. In particular a binary option and its equivalent event in the corresponding selected group may replace each other in any intersection with a third group. Indeed replacing that event in the selected group by the binary option also gives a full group, by incompatibility and the equal means. Apply the outside identity twice and subtract. The equality still holds in the pooled child after conditioning on a fourth group, since both descriptions are full outside the conditioning group.

Apply this substitution inside the symmetric triple by conditioning on one of the other two coordinates and summing over options. It replaces all three binary observations by the corresponding diagonal events in their selected groups. The triple on the selected groups is a probability array with the stated pair marginals by the conditional full-group identities. Every supported triple satisfies the three coordinate identifications, so its three differences have parity $e$. The first two differences vanish jointly with probability $1/4$. This forces (1) to be $1/4$ for $e=0$ and zero for $e=1$.

**Observations.** Compare with independent binary observations and no selected groups, all options generated by fresh bits as above. The observed binary bits in a test are pairwise independent. Each selected group has the prescribed law given its own difference and is independent of each other single difference. Consequently only the pairs of selected groups may differ from baseline. In the product array the total and all means are fixed for each old input. In the guarded array a varying joint can therefore only be a guard or guard-alternative entry against one register cell, or a pair inside the independent copy. Each such field depends on just **one** old test pair. In particular the full row of the guard cannot be provided for free.

Suppose the zero status in (1) can be read on expansions with at most $q$ adaptive probes of physical pairs, each returning both fields, with arbitrary computation between probes. Count any input-dependent preprocessing. Assume first exact deterministic answers. For each original input follow the baseline transcript. For a uniform selection, each probe on it sees a possibly changed entry with probability at most $`1/d^2`$. Before the first such probe the transcripts agree. The flip is independently fair, so success averaged over all tests is at most $`1/2+q/(2d^2)`$. This argument permits free singleton means, which never change. If the procedure is specified only on expansions, complete its decision tree arbitrarily on unused transcripts. The same bound holds for every fixed random tape and therefore for private coins.

For $`q\lt d^2`$ in the exact case, or $`q\lt d^2/3`$ with success at least $2/3$ on every expansion, the root test must accept **some** member of the list. Otherwise all members would require the indicated readout, contradicting the bound. Here even a fixed hardwired schedule of all test calls is polynomial, independently of the adaptive procedure. Only the at most three shared fair bits and at most two fresh bits appear in an individual pair probability. Multiplication by $2^5$ gives common integer masses. Generating each test takes polynomial bit work.

## Price and boundary

For a list of $m$ tests, take the disjunction of the $m$ root tests and the zero branch. On a nonzero input each branch enforces its preliminary checks before calling the root test. Every genuine old input is accepted by the corresponding argument. No forbidden input can pass. This uses the original terminal alone. The proof needs it on the prescribed raw encodings, or a paid conversion to its representation. If there is no standalone test, the forced early stops still concern coverage, with no bound here on the cost of recognizing them.

Each box edge is at most $`\binom{3u}2 K`$, so the product integers have $`O(w+u+\log r)`$ bits, where $w$ is the old unsigned width. The guard scale has the same order in bits and fits the larger grid. Each test map costs polynomially many gates in $r$ for the choices above, including generation of the product, preliminary checks and the [guard circuit](guard.md#bit-account). For a uniform comparison, generate the list as specified and include wire addresses, copies of the terminal description and their coefficients. For the shorter nonuniform list the hardwired choices cost polynomially many bits each.

If a terminal costs $L$ inequalities and each preliminary Boolean circuit costs at most $C$ gates, an upper bound for the original price is

```math
                   (m+1)(L+2N+4C+1).
```

Use the gate constraints of the [simulation](simulation.md#common-separator-and-precision) in each branch, with equations for the required outputs. For the [Balas convex hull formulation](https://arxiv.org/pdf/1711.00891#page=2) give each branch a weight $`\lambda\ge0`$, scale all right sides including equations by that weight, sum weights to one and sum the input copies to the final input. A zero weight forces zero in the corresponding input cube and can always use zero witnesses. Each positive weight can be divided out. At a binary input each positive branch must therefore use that exact input, even with unbounded auxiliary fibers. The only new coefficients beyond bounded integers come from the original right sides. For Boolean circuits use the same tests and a linear-size disjunction. This proves cost comparisons for a single separator. It does not prove that any of the required cheap standalone terminals exist.

[terminal.py](terminal.py) checks small tight bases, polynomial restrictions and confinement of changed fields on a second family. The two comparisons use the [earlier finite facet argument](../cc-design/rows.md) and the earlier triangle construction. Their new use is the independent test block and common terminal cover while the original row ranges over the entire grid.
