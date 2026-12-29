# When detached paths may have arbitrary colours

Consider the bit of **Other End of This Line** on synthetic mutual graphs. Use [the exact source conventions](traces.md). Let $p$ be the terminal vertex of the path starting at zero. Use the Boolean label circuit $L$ as before, and supply a nonnegative bound $k$ in unary. The two sides of the promise for $`b\in\{0,1\}`$ are

```math
L(p)=b,\qquad
L(a)=L(t)=b\ \text{for every detached path from }a\text{ to }t\text{ with more than }k\text{ edges}.
```

There is no restriction on the length of the path from zero, on the labels along cycles, or on the number or colours of short detached paths. A detached path here is a different component with at least one edge and two genuine endpoints. The source question uses the distinguished path as in [Goldberg, Papadimitriou and Savani, 2013, Section 2 immediately before Theorem 2.2](https://www.cs.ox.ac.uk/people/paul.goldberg/papers/a9-goldberg.pdf#page=5). The unary bound, label and promise are additional restrictions for this comparison.

**Result.** There is a polynomial description map to the forced bit at $K=2$. Exactly the terminal $p$ and the endpoints of detached paths longer than $k$ survive as answers, with their original colours. Thus the displayed condition is necessary and sufficient for this particular map to land on side $b$. When *all* detached paths are short, the bit can be specified at $p$ alone. When $k=0$ the promise is the agreement problem of [the first comparison](traces.md).

## A general fact about pairing ports

Let $A$ be the sources other than zero and $T$ the sinks. Use arbitrary circuits $M,N$ proposing partners. Accept a pair $(t,a)$ precisely when

```math
t\in T,\qquad a\in A,\qquad M(t)=a,\qquad N(a)=t.
```

For each accepted pair change $S(t)$ to $a$ and $P(a)$ to $t$. Leave all other proposals alone. Both updates can be computed separately from the old circuits. For example the forward check at $t$ evaluates $N(M(t))$ and the two endpoint tests, and the backward one starts at $a$ and evaluates $M(N(a))$.

The accepted pairs form a partial matching, since each end names its unique partner. No old mutual edge uses either changed port. Every new mutual edge uses a changed port, whose other end is therefore forced to be its accepted partner. This argument includes unreciprocated old proposals and malformed hints. Thus the edge set grows by exactly these directed pairs and the other endpoints are exactly the unmatched ones. The source and its verified first step stay intact even if the first step lands on a paired sink. No agreement within a pair is needed. For arbitrary hints one needs agreement on all unmatched endpoints. The partner of a sink need not belong to its component, so this general fact alone does not protect $p$.

## Selecting exactly the short paths

Use the original mutuality tests $i,o$ in the following circuits with $k$ successive copies.

```math
D(x)=\begin{cases}P(x)&i(x)=1,\\[0pt]
x&i(x)=0,\end{cases}
\qquad
F(x)=\begin{cases}S(x)&o(x)=1,\\[0pt]
x&o(x)=0.\end{cases}
\qquad M=D^k,\quad N=F^k.
```

On a path of length at most $k$ these functions link its two ends, as each stays put after its last genuine step. At larger length neither reaches the opposite end. This never pairs different components. On the path from zero the potential partner of $p$ is either interior, $p$ itself at zero steps, or the excluded zero source. Hence $p$ survives. Exactly the short detached paths close into cycles. In particular, a backward and forward pair on a one-edge component makes a two-cycle. Cycles, loops and isolated vertices supply no partners. This proves the result after the [locality-two encoding](two.md), which preserves each remaining answer.

If $r$ counts width and gates as in `traces.md`, the port circuits use $O((k+1)r)$ gates via a constant number of copies of the unrolled maps. Each stage shares its intermediate word across all consumers. With $R=(k+1)r$ this gives $O(R)$ vertex bits and $`O(R\log(R+1))`$ printed bits, with a uniform polynomial construction in the source list length including the unary parameter. The interface has no preprocessing access to $p$. A binary bound of unrestricted size would invalidate this cost justification.

For either $b$, take a one-edge path from zero to colour $b$ and a detached one-edge path with both ends of colour $1-b$ in a three-bit cube. At $k=1$ this is a mixed source instance whose image has only the desired answer. Subdivide the detached edge with a third vertex of colour $1-b$ and now its length is two. The image becomes mixed, even though $p$ has not changed. For a comparison with several surviving answers, give the longer detached path ends of colour $b$ instead. Unrestricted distinguished-path agreement remains insufficient for this map.

## Choosing the number of extra answers

The converse operation, inserting detached paths, gives a separate consequence of the same encoding. For any fixed input locality $K$ and any nonnegative binary $q$, one can multiply **each answer's multiplicity by $2q+1$** at output locality two. The colour projection is exact on both sides. This extends the tripling comparison in [the multiplicity ticket](https://github.com/amcnamara/research-complexity/blob/fae3c58e681f1128abb23a2b9079866ba571708a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-multiplicity/proof.md), which directly raises locality by two. The following argument includes the case $q=0$.

Expand the printed $K$-local tables on $m$ bits into fan-in-two gates, using $O_K(m)$ gates. Let $E(x)$ be the old nonzero endpoint predicate, including the exclusion of zero. Append an index $j$ of the bit length of $q$ (at least one bit), a tag, and a side bit. Use these unrestricted circuits first.

* In the block with index, tag and side all zero, retain the original proposals inside that block.
* At tag one, for each $j\lt q$ and $x$ satisfying $E(x)$, send both successor proposals to side one and both predecessor proposals to side zero, keeping $j$ and $x$. These two words have exactly the edge from side zero to side one.
* All unused words propose self in both directions. This includes unused indices, every tagged copy of zero, and copies of isolated or internal vertices. Nothing in these rules moves between the blocks.

The label is the original first bit of $x$ everywhere. The known source remains at zero. The comparator, endpoint predicate and multiplexers cost $O_K(m+\log(q+2))$ gates altogether. Now apply [the locality-two result](two.md) to the whole circuit. It preserves all the new answers. Their decoded old value is the $x$ field, and there are exactly $2q+1$ per old answer, with one of each extra pair in each orientation. The output width is $O_K(W)$ and the printed length $O_K(W\log(W+1))$ for $W=m+\log(q+2)$. Thus an instance with one answer can be sent to any specified positive odd number, even exponential in $m$, at locality two. The copies introduce no disagreement, so this construction concerns multiplicity alone. It gives no reverse reduction identifying one special answer among an arbitrary odd number.
