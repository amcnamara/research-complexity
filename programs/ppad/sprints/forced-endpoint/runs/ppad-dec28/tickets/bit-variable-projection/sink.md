# One sink suffices, even on a subsequence of widths

For the lower bound the original [matching](restriction.md) used a unique lift per label. Here are two strengthenings for the final implication.

**First**, it is enough that the only nonzero answers in the old instance are sinks and that **each** nonzero target endpoint must be a sink with a readable correct old label. There need not be a promise of injectivity. Zero must still be a valid source. Use a two-edge instance with just one old sink. Any finite directed graph of indegree and outdegree at most one has as many sources as sinks, by summing the degrees including loops. There is just one target source, so the target sink exists and is unique. This argument uses orientation.

For clarity, take the largest power of two $`n=2^k`$ with $`2n+3\le m`$, at sufficiently large $m$. Use a blue colour coordinate, two flags $a,b$, the array $x$ in physical positions $n$ through $2n-1$ with zero-based indexing, $n$ answer positions and zero padding. Suppress colour and padding, which both proposals set to zero. The [two-edge construction](criterion.md) with $n$ requests is

```math
             S=(1,a,X,(x_{A_i})_{i=1}^n),\qquad
             P=(b,0,bX,0).
```

All old rows are unary or constant. $X$ is any $n$-bit table, and every low bit of every $`A_i`$ is independent. Copies of one variable among old truth entries are allowed as a **substitution into** the print. In particular a fixed unary row of $P$ with entries $`0,X_j`$ implements $`b X_j`$. Both $P(0)=0$ and $P(S(0))=0$ hold. By the two values of $a$, the only possible tails are zero and $(1,0,X,0)$, and their successors give precisely the path

```math
        0\longrightarrow(1,0,X,0)
        \longrightarrow(1,1,X,(X_{A_i})_{i=1}^n).
```

All other words are isolated. The old sink is nonzero even for the zero array. Collisions are unrestricted.

Apply the [support lemma](restriction.md) to the **whole independent cube**, including $X$. Its proof is unchanged if a free variable has several literal occurrences already in the source print. With $`M\le Cnk`$, choose the constant threshold there giving at most $nk/16$ marked variables. Select $n/2$ queries with at most $k/8$ marks apiece. As there, use $`\lfloor k/2\rfloor`$ high bits for the mask and $`\lfloor k/4\rfloor`$ unmarked low bits per selected query for its independent input. Now fix **all** of $X$ to the mask interpreter for any one function $H$ on $`p=\lfloor k/4\rfloor`$ bits. In particular any marked $X$ bits take those required values. Fix all other query bits. The order matters because a target argument can contain both kinds of variables.

Now every projected field has bounded support. Check the sink of the new graph by the two compositions on a guessed word. Compare the $n/2$ selected label positions with the requested outputs. For the correct answer vector there is exactly one extension, and there is none for an incorrect one. This gives the same trivalent product tensor of volume $`O_C(nk)`$ as in the matching argument, for every chosen $H$. The topology may depend on $H$. The [uniform destinations](destinations.md) use **one** fixed $H$, varying only the shift pins. The [arity removal](arity.md) may choose a different $H$ for each table type. Neither use requires varying $H$ within a topology.

**Second**, arbitrarily large good widths with the same constant $C$ suffice. For the case without ports the shift bound contradicts such a subsequence directly. For arity removal at a fixed maximum arity $Q$, pick just **one** good width with $`k\ge16Q`$ large enough for the estimates. For a nonzero table on $`q\le Q`$ inputs with $`q\ge1`$, pin the outputs to one and batch at least $nk/(32q)$ copies of the table as in the arity argument. To replace $l$ occurrences repeat this entire network as often as necessary. Pin surplus copies at a one entry. At most $32lq/(nk)+1$ networks suffice. Thus the coefficient on $lq$ is independent of $Q$, and the single partial batch per table type costs an additive constant depending on the chosen good width. After fixing $Q$ this width is fixed before applying the exact batches lower bound.

It follows that if the [compression argument](compression.md) and its external inputs hold then every such projection has

```math
                      M=\omega(m\log(m+1)).
```

This is an asymptotic exclusion of **each** constant factor, with no effective rate asserted. With all binary name positions reserved, the target print consequently has length $`\omega(m\log^2(m+1))`$. The length of a route between vertices has played no role. The extension allows fixed label coordinates or a decoder with a fixed circuit of size $O(M)$ in the restricted model. It does not give the result for an arbitrarily costly decoder, a change of representation computed from the wiring, or mere preservation of a promised colour.
