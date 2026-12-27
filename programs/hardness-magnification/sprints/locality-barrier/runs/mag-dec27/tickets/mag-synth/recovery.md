# What changes when the same paid wires must recover the table?

**Decision.** A true vector of joint child certificates covering the table forces a sparse injection lower bound close to three gates per raw bit, subject to a recent external preprint. There is also an unconditional obstacle to making that requirement universal. For a prescribed sublinear number of observed wires, one can redesign **any** exact decider at additive cost $`N+o(N)`$ so that every fixed observation misses a large subcube of accepted inputs. The redesign preserves the size scale of the [decision endpoint](endpoint.md).

Throughout, $`N=2^n`$ and $`s=n^k`$ for any **fixed integer** $`k\ge2`$, including the square. Gates at both levels are charged De Morgan gates, with wires and fan-out free. The input is one table. An observation is a predetermined list of at most $D$ physical wires in the DAG, allowing inputs, outputs, intermediate gates and wires from different depths. Postprocessing is arbitrary and free. The choice may depend on the circuit but must be made before seeing the table.

## Accepted family

Let $`B_t`$ be the Hamming ball about zero of radius $t$. For sufficiently large $n$ the whole ball is accepted with

```math
w=\lfloor(k-1)\log_2 n\rfloor,\qquad h=\lceil n/w\rceil,\qquad
t=\left\lfloor\frac{s-4h2^w}{h}\right\rfloor
=(k-1+o(1))n^{k-1}\log_2 n .
```

This is [Yifan Zhang, v1, §5.2, p. 16](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=16) adapted from exponent six and the full binary convention. Split the address into $h$ blocks. Within a block of length $u$ make the $u$ negations once. Generate all equalities with the possible block values using ANDs along a shared binary prefix tree. The cost is at most $`u+\sum_{j=2}^u 2^j\le 4\cdot2^w`$. For each of at most $t$ selected addresses conjoin its $h$ block tests, then disjoin the results. The added cost is at most $`th`$ for nonzero weight. Zero uses one constant. The setup cost is $`O(s/\log n)`$.

This proves $`t/n\to\infty`$, at the square only logarithmically. The argument uses $`k\ge2`$ essentially. At $`s=n`$ it gives no such radius. In fact the compact catalog bound $`O(n\log n)`$ on log cardinality and $`\binom{N}{t}\ge(N/t)^t`$ already rule out balls of superlogarithmic radius there.

## A conditional lower bound for a shared vector

Use Zhang's [Sparse Injection and the 2N-to-3N Phase Transition, December 20, 2026](https://doi.org/10.5281/zenodo.25438060). This is an external preprint. The following two implications use its stated theorems. Neither depends on its upper bounds. The inspected v1 PDF has SHA-256 `16a6d92edea237a47eb31c4714e008c741de3417b4556b814847c7fe3c560f24`.

1. Suppose the **same** $D$ outputs allow exact recovery throughout $`B_t`$. A pair of child descriptions realizing the labels on disjoint halves suffices, regardless of how the witnesses are chosen. Evaluation on the corresponding rows is a decoder. Descriptions covering all but $u$ rows also suffice if we add $u$ raw wires to the width. This applies to one joint selection across two trees as well. A single certificate correct only on its subdomain need not suffice.

    Prune to the ancestors of the outputs, paying a shared gate once. Turn every gate into at most one full binary gate, using a repeated argument for NOT and any raw bit for a dummy. If the original cost was $S$, Zhang's [Theorem 1.1, pp. 2–3](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=3) gives for $`\ell=\lfloor(2t-2)/3\rfloor`$ and $`4\le t\le N`$

```math
S \ge 3N-4D-1-
N\min\left\{\tanh\left(\frac{n\ln 2}{2(\ell-1)}\right),
\frac{n}{3(\ell-1)}\right\}
\ge 3N-4D-1-\left(\tfrac12+o(1)\right)\frac{Nn}{t}.
```

At $`k=2`$ with two unary child states the width is at most $`2(2n^4+2n^3+5n^2+n+1)`$. The error from the last term is $`(1/2+o(1))N/\log_2 n`$. Different layers of the same circuit cannot be charged by adding copies of this bound.

2. More generally, fix $`0\lt\delta\le1`$ and suppose $`S\le(3-\delta)N`$ and $`\delta N\ge100(D+t+1)`$. By [Theorem 4.6, p. 12](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=12) there is a set of $t$ coordinates whose image for **each** fixing outside has size at most $`2^{t-K}`$, where

```math
K=\left\lfloor\frac{t}{12\lceil64n/\delta\rceil}\right\rfloor .
```

Fix the outside to zero. All inputs of this cube are YES. Under the uniform law **on this cube**, a decoder receiving these wires and at most $a$ further fixed-width bits can recover the input in a list of length $L$ with probability at most $`\min(1,L2^{a-K})`$. There are at most $`2^{t-K+a}`$ messages and each deterministic list covers at most $L$ inputs. Average over independent decoding coins. Thus for $`D=o(N)`$ even constant worst-case success on the ball with $`a+\log_2 L=o(t/n)`$ requires $`(3-o(1))N`$ gates. This conclusion concerns one deterministic observation circuit. The adverse cube depends on it.

In either argument the decision bit alone is constant on the entire ball. A claim of necessary recovery in a general decision DAG would require another theorem.

## A decision redesign defeating every fixed observation

Here the only hypothesis on a Boolean function $F$ is $`B_t\subseteq F^{-1}(1)`$. Take **any** decider of size $C$ and integers $`r\ge2`$, $`M=rt\lt N`$, $`t\ge1`$. Partition the first $M$ coordinates into $r$ blocks of size $t$ each. Call a block active if its OR is true. Let $G$ test whether there is any nonzero outside coordinate or at least two active blocks. Feed the old decider the first $M$ bits ANDed individually with $G$, and the outside unchanged. When $G$ is false the original input and its all-zero replacement both lie in $`B_t`$. Otherwise the input is unchanged. This is an exact decision circuit.

To test for two active blocks, build a binary tree over block activities. At each internal node take the AND of its two child activities. The OR of these collision bits detects two active leaves, by their lowest common ancestor. A subtree needs an OR to communicate activity to its parent, except at the root. Arbitrary fan-out is allowed.

| Operation | Additional gates |
|---|---:|
| Within-block ORs | $`M-r`$ |
| Outside OR | $`N-M-1`$ |
| Collision ANDs | $`r-1`$ |
| Internal activity ORs | $`r-2`$ |
| Combining collisions and then outside | $`r-2+1`$ |
| Input masks | $M$ |
| Total | $`N+M+2r-5`$ |

Balanced trees give $`O(\log N)`$ added depth. Now consider inputs supported in **one nonempty block**. Every physical wire is either a function only of the active block index, or a disjunction of a fixed nonempty subset within one block. The latter includes each raw bit there. Indeed all outside and collision bits vanish, the activity tree sees only the index, and all masks and inputs to the old decider are zero. Its entire internal trace is constant on these inputs.

Choose any $D$ wires. Some block has at most $`\lfloor D/r\rfloor`$ local observations. In that block set an anchor bit and one representative of each observed disjunction to one, allowing repeats. Set all other blocks and all outside bits to zero. All taps are constant as the remaining bits of this block vary. The resulting YES cube has dimension at least

```math
t-1-\lfloor D/r\rfloor .
```

The cube may depend on the selected wires. This also gives a bound $`\min(1,L2^{a+1+\lfloor D/r\rfloor-t})`$ on success with $a$ extra bits and lists of length $L$ under the cube's uniform law.

**Two orders of quantifiers.** For a prescribed $`D=o(N)`$ and $`1\ll t\ll N`$, use $`r=\lceil\sqrt{N(D+t)}/t\rceil`$. Then $`M=o(N)`$ and $`D/r=o(t)`$. The minimum cost of an exact decider hiding a cube of this dimension from **every** selection of at most $D$ taps lies between the unconstrained minimum and that minimum plus $`N+o(N)`$. For one circuit family serving **all** sublinear $D$, take $`r=\lfloor(N-1)/t\rfloor`$. The same $`(1-o(1))t`$ dimension guarantee holds and the overhead is at most $`2N+o(N)`$.

Consequently an upper bound at the existential polynomial-overhead scale in [the decision implication](endpoint.md) persists with these hiding constraints. This excludes the claim that every such small decider must already contain a sublinear set of fixed wires revealing all sparse YES inputs. The construction does not address exact size minimizers, a specified tight linear budget, adaptive inspection, adding fresh computation, or a weaker requirement such as distinguishing only pairs with distinct completion sets.

## A larger fiber at a higher redesign cost

For $`1\le t\le N/2`$ partition all $N$ inputs into $t$ balanced buckets. Mask **all** bits by a guard testing for two ones in at least one bucket. It is the OR of the sibling collisions over the separate bucket trees. When false the input has weight at most $t$, so correctness holds. Counting $N$ masks, $`N-t`$ collision ANDs, $`N-2t`$ activity ORs and $`N-t-1`$ final ORs gives overhead $`4N-4t-1`$.

Restrict to inputs of weight one in each bucket. The only varying wires are raw bits and disjunctions indexed by subtrees within a bucket. These sets are laminar. A collection of $`d_i`$ such tests in bucket $i$ produces at most $`d_i+1`$ patterns. The smallest observed set containing its chosen bit determines every answer, including the separate possibility of no containing set. By the arithmetic-geometric mean inequality the total observations distinguish at most $`(1+D/t)^t`$ patterns. There are at least $`(N/t-1)^t`$ inputs, hence a joint fiber of size at least

```math
\left(\frac{N-t}{D+t}\right)^t.
```

For $`D=\mathrm{poly}(n)`$ its log size is at least $`(1-o(1))nt`$. The bound uses physical gate traces on a sphere subset. [Hongmin Li, October 25, Theorem 1](https://zenodo.org/records/24054918/files/paper.md) obtains large fibers from the smaller **target catalog** of an arbitrary threshold-transfer map for one-tape magnification. Here even $D$ large enough to name the full source catalog is permitted. The trace restriction after redesign supplies the deficit. The counting step itself is elementary. Priority of the redesign is open.
