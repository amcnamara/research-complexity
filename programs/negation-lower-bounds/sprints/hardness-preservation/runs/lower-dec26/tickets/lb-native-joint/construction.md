# Individual physical specializations need not compose

**No for the specializations in (4).** The [single-block theorem](https://github.com/amcnamara/research-complexity/blob/4843c98aff0e557a4c2ce10afea5cb360da6ee4e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/obstruction.md) retains the wires meeting the designated vertices and sets each other physical occurrence to a constant. Even allowing arbitrary choices of those constants, there need not be an exact OR on linearly many hard surviving blocks. The following example withstands a small linear fraction of extra fixes among the retained wires. It also allows arbitrary constants on the discarded blocks.

The original blocks are perfect matching tests with **all bits essential**, on identical sparse hosts. Every bit has at most two occurrences. Two vertices per block meet every occurrence except a matching of possible second reads. At most **one** of those second reads occurs in any isolated clique. Specializing any single block by setting all these second reads to one and every other block to zero gives back that very same hard test. Yet making the physical choices together is impossible with the stated retention. We quantify the restriction on the alphabet below. Allowing many more deletions can change the answer.

## Host, alphabet and geometry

Use $`d=4^p`$ for a large integer $p$ and $`h=\lfloor d/3\rfloor`$. Number blocks by $`[d]=\{0,\ldots,d-1\}`$. Start with the pruned hard host on $h$ vertices per shore from [the sparse matching premise](https://github.com/amcnamara/research-complexity/blob/4843c98aff0e557a4c2ce10afea5cb360da6ee4e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md). Use $`E\subseteq[d]`$ to index its $e$ edges, $`h\le e\le3h\le d`$. For each block $b$ take the disjoint union of that host, $d$ isolated pairs joined by one edge each, and $`4d`$ disjoint four-cycles. Write

* $`x_{b,j}`$ for the core matching flags, $`j\in E`$,
* $`w_{b,i}`$ for the mandatory pair flags, $`i\in[d]`$,
* $`u_b`$ for the $`16d`$ cycle flags.

A block passes if there is a perfect matching $M$ of the core with all flags on, every mandatory flag is on, and each cycle admits one of its two perfect matchings. A chosen matching on each cycle gives a word of $`4d`$ bits. The word specifies **two** addresses $`j,a\in[d]`$ by the decoder below. Every pair of addresses is possible.

There are $`e+17d`$ independent labels per block, all essential since each occurs in some perfect matching and every matching is minimal. The maximum degree is three and the side size is $`h+9d`$. Setting all mandatory and cycle flags to one recovers the hard core. Thus under the same premise the monotone cost is $`2^{\Omega(d)}`$ in the binary AND/OR basis with free constants and arbitrary sharing.

Use two selector vertices $`S_b,T_b`$ per block. At $`S_b`$ put one physical edge per logical flag of $b$. At $`T_b`$ put a second edge for each $`w_{b,i}`$. Put one more edge for each $`x_{b,j}`$ at

```math
L_j R_{b\oplus j},\qquad j\in E .
```

Here $`\oplus`$ is bitwise exclusive OR on $`2p`$ bits. Call this last occurrence $`y_{b,j}`$. It reads $`x_{b,j}`$ before specialization. The pairs for fixed $b$ form a matching. No two addresses reuse a physical edge. The $S$ and $T$ leaves are separate banks. Altogether there are $`d(2e+18d)`$ variable edges, at most two per label, with disjoint alphabets across blocks.

## Exact list of certificates

Every certificate chooses an owner $b$, one core perfect matching $M$, and one cycle word specifying $`j,a`$. It always requests all the chosen cycle flags and all mandatory flags at $`S_b`$. It has one of the following forms.

| Form | Core requests at $`S_b`$ | Requests at the second selector | Dispersed request |
|---|---|---|---|
| Ordinary | All of $M$ | All mandatory flags at $`T_b`$ | $`y_{b,j}`$ if $`j\in M`$, none otherwise |
| Mixed, first choice | All of $M$ | Just $`w_{a,b}`$ at $`T_a`$ | None |
| Mixed, second choice | $`M\setminus\{j\}`$ | Just $`w_{a,b}`$ at $`T_a`$ | $`y_{b,j}`$ |

Both mixed forms require $`a\ne b`$ and $`j\in M`$. Crucially all three forms use the **same physical edges** for each request in a given bank. There is no mixed-only variable that can be deleted to turn off a form.

With the original wiring a passing owner supplies an ordinary certificate. Every form forces the owner to pass, because the two reads of each core flag agree. This proves an exact OR on the full cube, including inputs with many active blocks. With every other block zero, only ordinary certificates of $b$ can succeed. The vertices $`S_b,T_b`$ cover all their variable edges except possibly one. Conversely any $`o(d)`$-vertex set leaving only $`o(d)`$ exceptions in every original isolated witness must contain both selectors, since the two stars of $d$ mandatory edges occur in each such witness. Enlarging this set by $`o(d)`$ vertices meets at most $`o(d)`$ of the dispersed matching.

## Implementing precisely these certificates in the same graph

Use independent parts. A transversal selects one vertex per part. Within-part edges are zero. Unspecified pairs across parts are constant one, subject to the consistency checks below.

1. Use parts $`(S_b)_b`$ and $`(T_t)_t`$. At each bank use one two-option part per possible request. The on option reads the designated variable on its pair with the chosen bank selector. The off option has constant one there. For example the on option in position $i$ of the second bank with selector $`T_t`$ always reads $`w_{t,i}`$.
2. Use two further parts $`(L_j)_{j\in E}`$ and $`(R_z)_{z\in[d]}`$, each with a dummy option. Between real options the pair reads $`x_{z\oplus j,j}`$. A dispersed request specifies both real indices. A missing request specifies two dummies. Pairs involving a dummy are constant one across these two parts.
3. Check the displayed certificate rules by a Boolean circuit on guesses. The selectors and the last two parts must agree with their index wires, including dummy indicators, by fixed pair comparisons to the wire choices. Each on/off part must agree with its respective request bit. Guess the owner and second selector indices, mode, matching indicator vector and cycle word. Verify exactly one selected edge at every core vertex by constant-degree checks. Decode the cycle word. Expand binary indices into one-hot vectors by branching on successive bits in a binary tree of $`O(d)`$ nodes. This implements the membership check $`j\in M`$, the deletion of the selected position, the singleton request at position $b$ for a mixed certificate and the request vectors in the table. Enforce the second selector index $`t=b`$ or $`t=a`$ as appropriate. Compute the right dispersed index by bitwise exclusive OR. All these tests and vectors together cost $`O(d)`$ gates of fan-in at most two.
4. Give each signal its own binary part, and each gate a part of at most four options, one per consistent input and output row. Restrict constants and the accepting output to their prescribed values. Across parts require equality on each common signal. Guesses and gate evaluations are vertex choices. Their checks use only constant edges. A full transversal is exactly a successful evaluation with the requested edges present, since the wire values determine every gate row. Every certificate extends to a transversal by the same evaluation.

For the decoder put $`m=2^p=\sqrt d`$. Split the $`4d`$ cycle choices into four arrays of $`m^2`$ bits, two per address. To force one half-address $`z\in\{0,1\}^p`$, repeat each bit of its Walsh–Hadamard word $`(\langle z,t\rangle\bmod 2)_t`$ exactly $m$ times. Decode by majority per group, ties to zero, then return the unique word index at distance strictly below $`m/4`$ if present, or zero by default. Two different words differ on exactly half the indices by pairing indices differing in a coordinate where the messages differ. This is the standard [Walsh–Hadamard distance calculation, Theorem 23.1](https://people.seas.harvard.edu/~cs125/fall16/lec23.pdf#page=2). Up to $`d/64`$ altered bits in the full input can spoil at most $`2(d/64)/m=m/32`$ majorities per array. Thus **every** completion with those alterations gives the prescribed two addresses.

Counting $m$ bits costs $`O(m)`$ binary gates by a balanced adder tree, since level $r$ has $`m/2^r`$ adders on $`O(r)`$ bits. Use $m$ such counts for the majorities and $m$ for the distances to the fixed words. Comparisons and selecting the index fit in $`O(m^2)`$ gates as well. The overall decoder therefore fits in $`O(d)`$ graph vertices.

Let $P$ be the part count and $N$ the core vertex count. Fix an absolute integer $C$ with $`P\le N\le Cd`$. For each sufficiently large $v$ take $d$ the largest power of four at most $`v/(4C)`$, so $`d=\Theta(v)`$. For $`k=\lceil v/2\rceil`$ add $`k-P`$ mutually adjacent fillers joined to every core vertex, then $`v-N-k+P`$ isolates. Both counts are nonnegative. Every $k$-clique must use all fillers and saturate all parts. All other native edges are constants, exactly $`\binom v2-d(2e+18d)`$ of them. The following specialization argument changes only variable wires in this one graph.
