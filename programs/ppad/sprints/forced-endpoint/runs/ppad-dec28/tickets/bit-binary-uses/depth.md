# Adaptive depth at the least joint use bound

For the [binary promise](../../../../../../CONTROL.md) with exactly one nonzero endpoint, let $D$ cap the number of times each coordinate is named across both maps, including unused arguments. An exact deterministic query chooses one map, one coordinate and **any** input word, receiving one output bit. Public information includes all arities and ordered tables, width, promise and family. The names are hidden. Computation and the choice of each new query from all earlier answers are free. Charge the maximum number of tests on any promised input. No coins or preprocessing of the hidden records are supplied.

**The least fixed cap admitting $`\Omega(m\log m)`$ depth is two.** At $D=2$ the lower bound already holds on the [clock family](maps.md). On its displayed scales even $kn/8$ adaptive probes cannot determine the bit. Every other endpoint in that family is a sink and there is only one per input.

## Why one fails

Write $d$ for Hamming distance. At $D\le1$ each changed output of either map needs a different changed input name. Thus

```math
d(Sx,Sy)+d(Px,Py)\le d(x,y).
```

Suppose there are three consecutive edges from the source, through $0,U,V,W$. Comparing $0,U$ gives $d(U,V)\le d(0,U)$. Comparing $U,V$ gives $d(V,W)+d(0,U)\le d(U,V)$. Thus $V=W$, incompatible with unique predecessors on a path from a source. Indeed $P(W)=V$ and $P(V)=U$ would give $U=V$, hence $U=P(V)=P(U)=0$. This argument needs no arity bound.

With public tables $U=S(0)$ is known. Reading all of $V=S(U)$ and $P(V)$ identifies the sink in at most $2m$ tests. If $P(V)=U$ use $V$, otherwise use $U$. This suffices even with multiple agreeing answers. At $D=0$ the edge from zero is the only edge and its head is public.

## Choices for the adaptive transcript

Use the [layout and names](maps.md#layout) with $`B=2^k`$, $`n=256B^4`$, $m=16n-1$. Group the three variable addresses $`S_{X_a},P_{X_a},S_{s_a}`$ by triple index $a$. A query to one of them records for that index the entire mask of $n$ supplied $X$ bits and the entire mask of $8n$ supplied pool bits. It costs one test. Other addresses have public replies on every word and need no log. The **column** of a position is its string of bits down the masks recorded for the specified index. In particular two matching columns at an index give XOR zero on every recorded query there, regardless of which of the three addresses was probed.

Each variable address starts pending. A pending address replies zero until committed. A committed address always replies with the actual XOR of the supplied bits at its two fixed names. We commit only when the chosen pair preserves every earlier reply to that address. At each index with $k$ queries already recorded, immediately **before** another variable query there, commit every still pending address at that index to a fresh pool XOR. Use the same rule for remaining pending addresses at the end. This never runs out of names. There are at most $3n$ addresses and even after reserving $6n$ names over $B$ pool positions remain. With at most $k$ earlier masks, two unused positions have matching columns. Choose them, remove them from the pool and continue. The mask on the triggering probe need not match. Its reply uses the new pair.

Thus an index with at most $k$ recorded masks, called light, has no early forced pool commitments. Away from the live entries already chosen, all its data addresses are pending. Heavy indices cannot be selected as new live entries or as the final guard. The spares only need to stay inactive. Their data addresses may already be committed to pool pairs.

## Many light rows can be used twice as parents

Keep a set of **used** data indices, consisting of live positions and all their reserved spares. Each new signal costs one plus two. We will also need one spare and may set aside a fresh guard index at the end. The total at all times is bounded by

```math
3H+2=3k(k+1)/2+2\le 3B^2+2\lt 8B^2\lt n/8.
```

For each light row $a$ consider its equivalence classes on **all** $n$ data positions by equality of columns. Call a position bad in this row if its class has size at most $`8B^2`$. Since there are at most $B$ classes, at most $`8B^3\le n/64`$ positions are bad there. Call a position good if it is bad in at most $n/8$ light rows. Counting the incidences in both directions shows at most $n/8$ positions fail to be good. The property is measured at a particular time. If any fixed row receives no new variable probe, both its light status and all its classes stay unchanged.

Break the transcript into $k$ successive blocks of $n/8$ probes. These are blocks for accounting only. The tree can branch after **every** answer. Each layer $d$ of the triangle is selected just before block $d$. For the first layer choose arbitrary fresh positions and spares. All positions are good before the first probe. Every chosen XOR can use the specified clock read and its own inactive spare. No earlier masks need matching.

Suppose layer $d$ has been chosen, with every live position good just before block $d$. Answer that block as prescribed. To choose an entry of layer $d+1$ after the block, its two parents are specified positions of layer $d$. Exclude the following row indices.

| Exclusion | Number at most |
|---|---:|
| Heavy at the end of the block | $n/8$ |
| Touched by a variable probe in the block | $n/8$ |
| Bad for the first parent among light rows before the block | $n/8$ |
| Bad for the second parent among light rows before the block | $n/8$ |
| Currently failing to be good as a position for the next block | $n/8$ |
| Already used, including earlier choices in this layer | $n/8$ |

For the first line the total is at most $kn/8$ probes. For the parent lines use their goodness at the preceding selection. At least $n/4$ choices remain. Choose one. This index was light before the block and its log has not changed since then. Each parent has more than $`8B^2`$ equal data columns there, counting its own. Take distinct fresh spares from the two classes in succession, always excluding the current used set including the new live index and the first spare when selecting the second. This is possible even if the classes coincide. Reserve both as inactive forever. Commit the two data addresses to the corresponding parent-spare pairs.

Both new replies are consistent with all past tests. The chosen position is now good for the next block. No logs change between selections within a layer. An index may serve two future children, but only once per map by the triangular layout. The commitments fill exactly the data positions in the formulas of [the signal construction](maps.md#signals-whose-names-can-be-hidden).

## Two complete descriptions on the same branch

After block $k$ use the same exclusions with just the last position $`a(k,0)`$ for both parents. Select a fresh guard index $g$ and one matching fresh spare. Its guard address is pending and all earlier replies there were zero. Complete it with a fresh matching pool pair and finish all other pending addresses by the pool rule. This gives the long graph. For the short graph replace just this guard pair by the last signal and its chosen spare. The latter is inactive in both graphs. The replacement still gives zero at every earlier guard query and it respects the use cap.

If the tree has stopped early, extend the experiment by public probes. Neither graph need depend on any branch other than the one just seen. Each address and its answer agree inductively with the constructed history on **each** completed graph, so they lead to the same leaf, including in the early case. The [edge proof](maps.md#a-guard-that-deletes-the-suffix) gives opposite unique colours. Consequently depth must be strictly greater than $kn/8$.

The transcript is possible even if all the clock and copy wiring, spare capacity, sorting convention and layer sizes are disclosed. A query to a public helper returns its formula on the supplied bits. No public output varies with a choice of live index, spare or pool pair. The adversary has paid for masking every variable record, including both directions of the data. Replacing the disjoint pool by a single known zero pair would invalidate the argument on inconsistent inputs.

## Scaling and other observations

Widths $16n-1$ increase geometrically, with $n$ multiplying by sixteen at each step. Choose the largest fitting scale and append public zeros. They contribute neither edges nor information about the hidden records. Then $n=\Theta(m)$ and $k=\Theta(\log m)$. Conversely a fixed list of $O(\log(m+1))$ words can realize all assignments to at most four coordinates. The probability of missing one of at most $`\sum_{i=0}^4 2^i\binom{m}{i}`$ assignments on $q$ independent uniform words is bounded by the sum of that many terms $`(15/16)^q`$. Choose $q$ large enough for the sum to be less than one. Fix a successful list. It separates any distinct functions of at most two named bits, by considering their combined support. Reading both maps on every word therefore suffices for the bit and full search in one list. This is the usual [universal-set argument](https://arxiv.org/pdf/1706.06934v1#page=6), specialized here to constant arity.

* **Whole access.** Each whole observation returns both maps at one supplied word and costs at most $2m$ individual probes to simulate. On the clock family and hence in the full unique class at $D=2$, adaptive and fixed-list whole depths are $`\Theta(\log m)`$. Reading only one map per whole observation changes this by at most a factor of two.
* **Printed bit for the clock family.** Exactly $n$ printed probes suffice and are necessary, even with adaptive access. For each guard inspect the digit of weight $8n$ in the first name in $`S_{s_a}`$. It is one exactly for a pool pair. A short input has one exception. Conversely on any fixed long input with fewer than $n$ printed probes, some guard predicate record is untouched. Change just this predicate as above, using any fresh spare different from the guard index. No column condition is needed for printed access. Every record still has the same arity and table. This proves the lower bound even for the bit.
* **Full search for the clock family.** A unique vertex yields the bit for free. For an adaptive printed upper bound also inspect the same digit of all $`S_{X_a}`$ to determine the live indices. Read both maps' names at the $H$ live data positions. With all inactive data and all guards zero, these and the public clock determine every threshold value at the known endpoint time, for example by evaluating the forward data equations from zero up to that time. This costs $`2n+O(H\log m)=O(n)`$ printed probes. The printed bit test alone need not identify the endpoint. For semantic and whole access the general upper bound already gives the full answer.
