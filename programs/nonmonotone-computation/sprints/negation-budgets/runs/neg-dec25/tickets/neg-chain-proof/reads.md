# Which reading restrictions survive redesign?

Use the [same graph on two paths](cut.md#linear-source-lengths-and-costs), the same two ports per vertex and the same total answer $f$ on $`N=2n`$ independent inputs. Each path gives a positive circuit $`T_i`$ with $`3n-2`$ binary gates from [the two-state construction](twice.md#a-path). Every proof of $`T_i`$ picks exactly one port per vertex and those choices are independent on path $i$.

## Decomposability by essential inputs

Call a positive DAG semantically multilinear if, at every AND, the two functions at the child gates depend on disjoint sets of raw inputs. Syntactic overlap is permitted. Compare [Jukna, Definition 3, Lemma 7 and Theorem 4](https://web.vu.lt/mif/s.jukna/ftp/readk-rev.pdf#page=18).

**Support languages.** Suppose the semantically multilinear producer $Q$ agrees with $D$ at every word with $`G=0`$. For every language depending only on the port support, sound on the full cube and covering the positive pivots, the producer size times the chosen table width is exponential.

Indeed each independent orientation is a minimal one of $Q$. Every strict subset still makes the guard zero and loses occupancy. At a minimal one of any positive semantically multilinear circuit there is a proof using each present input exactly once and no other input. At an OR use a passing child. The word must also be minimal there. At an AND choose a minimal passing subset for each child. Such a subset uses only essential inputs of that child, since removing any present bit from it causes failure. The two subsets are therefore disjoint, and their union must be the original word by minimality. Induct to the leaves, with constant one using no inputs. This is the minterm argument of Jukna's Lemma 7.

A passing proof in $K$ exists on the orientation and has that exact support. Membership by support puts the repetition-free proof in $K$ as well. Apply [the overlap bound (2)](cut.md#any-sound-language-with-a-limited-number-of-repeated-labels) with $`k=0`$.

**Tagged languages.** Now permit the language to inspect proof choices. Split the vertices into two nonempty parts $`X,Y`$ and write $`D_X,D_Y`$ for their occupancy tests. Use

```math
Q=(D_X\lor T_1)\land(D_Y\lor T_2).
```

Each path implies occupancy on the whole graph. The children therefore compute just $`D_X,D_Y`$, and the only AND with overlapping syntactic scopes has disjoint essential input sets. The producer computes $D$ exactly, with $`2n-2+2(3n-2)+3=8n-3`$ binary gates. It reads at most two ports per vertex counting multiplicities on every proof.

Accept just those proofs taking both path branches. Then $`J=T_1\land T_2`$. The proof of [the single exceptional product](twice.md#the-single-exceptional-product) gives soundness and coverage. Every gate matrix is a single rectangle or empty. In fact a complete proof passes exactly when it uses neither forbidden occupancy tag. This factors into the test inside the hole and the test on the context, even with shared leaves. Thus $`w=1,t=0`$. On the all-zero-port orientation the two path choices give the same support as the two occupancy choices, with opposite membership. This distinction is essential here.

## A consequence for the answer itself

Use [Jukna's read convention](https://web.vu.lt/mif/s.jukna/papers/abs_readk.html). A positive circuit is read-$k$ if **each** prime implicant has **some** produced term with exactly those input labels and multiplicities at most $k$. Syntactically read-$k$ bounds them in every produced term. A term is exactly one unfolded proof, with constant-one leaves ignored. The limit applies to repetitions of a raw bit within that proof, independent of wire fan-out.

For these $N$-input functions one has the following simultaneous bounds.

| Gate class | Answer | Binary size |
|---|---|---|
| Positive, read one | $f$ | $`2^{\Omega(N)}`$ |
| Positive, syntactically read two | $f$ | $`O(N)`$ |
| Positive, syntactically read one | $`f^*`$ | $`O(N)`$ |

**Lower bound.** Take an arbitrary positive circuit computing $f$ as producer and keep every proof. This automatically gives a sound test and one rectangle or fewer per gate. Every independent orientation is a prime implicant of $f$ because deleting any port destroys occupancy. Read one therefore supplies the selected proofs in (2) at $`k=0`$. The binary size is at least $`(17/16)^{N/160}`$. The exponential conclusion even survives allowing $`\epsilon n`$ distinct repeated labels per selected proof for $`\epsilon=2^{-16}`$, with unrestricted repetition counts on those labels. Only the maximal independent orientations need this guarantee. By [Jukna's Theorem 4](https://web.vu.lt/mif/s.jukna/ftp/readk-rev.pdf#page=20) the read-one lower bound also applies to semantically multilinear De Morgan circuits, with negations at inputs. That implication uses the cited theorem.

**Upper bounds.** For $f$ compute $`A\lor(T_1\land T_2)`$. This costs $`(4n-1)+(6n-3)+1=10n-3`$ gates. A proof of $`A=D\land C`$ uses each raw bit at most twice. The other branch has the same bound. For $`f^*(x)=1-f(\mathbf 1-x)`$ dualize the positive expression for $f$ in [the model](cut.md#total-source-and-target), obtaining

```math
f^*=C\lor\left(D\land\bigvee_{uv\in E}(z_u\land z_v)\right).
```

Use the [matching orders](escape.md#costs-and-scope) to supply the edge alternatives with the two distinguished ports changed from one to zero. Every such proof uses just one port per vertex. A proof of $C$ uses two different bits. With $l$ orders the cost is at most $`(2n-1)+n+2l(n-1)+4e`$ gates. To cover odd lengths conjoin $f$ with one new input, which adds a single gate and dualizes to an OR. A read-one implementation would give one for $f$ by fixing the new bit high, since every prime implicant of $f$ extends by that bit.

[Section 8, Lemma 8 of Jukna's revision](https://web.vu.lt/mif/s.jukna/ftp/readk-rev.pdf#page=24) already gives a read-one versus read-two separation and a cheap dual for blocking rows and columns of a square array. The displayed lower exponent there is proportional to the square root of the input count. Here the exponent is linear in the input count and the proof permits a small linear number of repeated labels. This comparison does not address lower bounds against read two or gaps between larger read allowances. The same $f$ has a linear-size unrestricted positive circuit.
