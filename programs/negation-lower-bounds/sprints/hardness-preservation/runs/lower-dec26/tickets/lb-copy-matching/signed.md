# What follows for signed circuits

This is a separate consequence for actual circuits. It assumes the [candidate real matching bound](matching.md). The selector, cost scale and original Boolean NOT budget come from [SYNTH](https://github.com/amcnamara/research-complexity/blob/db8c172b2c5edaf934468a652a146dfac86157b3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-tradeoff/selector.md). We vary the positive basis and give an extraction that only samples votes after choosing a block.

Take $v$ vertices and $`N=\binom v2`$ edge inputs to native ceiling HALF-CLIQUE. The same claims hold for [the fixed K3 family under the root restriction](https://github.com/amcnamara/research-complexity/blob/11a835b0a8bb8b8ef4708daabf84cbff2baceab1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/bound.md#restricting-the-fixed-output), with $`v=\lfloor\sqrt{n/8}\rfloor`$ for its ambient length $n$. The restriction fixes the two recursive children to opposite answers and the unused bits to zero. Require success at least $`2/3`$ on each input under an input-independent finite mixture, with total gate cap $s$ and Boolean NOT cap $q$ on each draw. This includes exact computation. Gates count once, with free wires, fan-out and constants and unrestricted depth. Write $`H=\min\{v,N/2^q\}`$ and take binary logs.

| Positive gates | Necessary bound |
|---|---|
| Binary monotone real functions | $`\log(s+2)=\Omega(\max\{\log N,H\})`$ |
| Boolean increasing multislices of span at most $d$ | $`(d+1)\log(s+H+2)=\Omega(H)`$ |

In the first row the NOT input is a bit. One can allow complementing the result of an increasing threshold on one real input by adding that threshold as a unary positive gate and then complementing the bit. Threshold the final output to a bit as well. Use these thresholds even after fixing earlier NOT outputs. This extension costs at most $`q+1`$ extra gates. A sign change of an arbitrary real number is outside the statement. In the second row a gate can read arbitrarily many positions with repeats, as in [the simulation](peeling.md). Both bases can compute AND and OR on bits and a majority of $t$ bits with $`O(t+1)`$ gates.

## Choosing a block before sampling

Here is a direct version of the [finite vote argument](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/PackedNegations.lean#L174-L205). Suppose projection from a target yields the OR of $`b\ge 12\cdot2^q`$ independent copies of a nonconstant function $g$ on $m$ bits with $`g(0)=0`$. Every circuit draw sees these same labels. Then $g$ has an **exact positive** circuit in the respective basis of size

```math
O\big((m+1)(s+1)\big). \qquad (11)
```

For a draw write $`R(X)`$ for the binary number formed by the inputs to the NOT gates in topological order, and $`C(X)`$ for the draw's answer. Then $`0\le R\le2^q-1`$ and $R$ is nondecreasing. On comparable inputs the first different bit has all its earlier NOT outputs fixed, so can only increase.

Start with all blocks zero. Before trying block $i$, let $X$ have fixed losing inputs on previous blocks, zeros elsewhere. Write $`X[z]`$ for replacing block $i$ by $z$. If some $`g(z)=0`$ gives

```math
\Pr[R(X[z])\gt R(X)]\gt 1/12,
```

fix that block to this $z$ and continue. The choice is common to all draws. Each such move raises the expected rank by more than $`1/12`$ without changing the target answer. We must stop at a block where every losing $z$ has probability at most $`1/12`$.

At this block take the following test for each draw. Use the rank on its **fixed** $X$ and compute

```math
[\,2R(X[z])+C(X[z])\ge 2R(X)+1\,] .
```

This costs $`O(s+1)`$ positive gates by the [frozen sweep](https://github.com/amcnamara/research-complexity/blob/fb7aa3d63777f89809b4401c09ad84d33b91a18e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/copies.md#a-wider-test-than-constant-transcripts) from [Fathi, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). Fix each NOT output to its value at $X$ and evaluate all remaining gates once on $`X[z]`$. Starting at the resulting answer, in reverse order take OR with the frozen circuit's bit entering each NOT whose record bit is zero, AND for a one. The earliest differing bit determines the comparison because its true input agrees with the frozen evaluation. On equality the answer is exact for that draw. This works even if individual draws compute nonmonotone functions and later NOTs read earlier ones.

On yes inputs the test accepts whenever the draw is correct. On no inputs a false positive requires an incorrect draw or a rank rise. Thus success is at least $`1-1/3-1/12=7/12`$ pointwise. Majority of $`t=144(m+1)+1`$ independent tests has error at most $`\exp(-t/72)`$ by the bounded independent trials inequality. Union bound over the $`2^m`$ words leaves a fixed correct sample. This proves (11) without controlling every draw on the entire ambient cube. For exact circuits, [the deterministic disjoint reduction](https://github.com/amcnamara/research-complexity/blob/b9299179d5636a5f938fc013517374bfea4be87d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/panels.md#removing-nots-and-rounding-the-bound) instead uses just $`2^q`$ blocks.

## Applying the selector

Choose

```math
h=\left\lfloor\min\left\{\frac{v}{24},\frac{N}{1152\cdot 2^q}\right\}\right\rfloor,
\qquad m=3h .
```

If $H$ exceeds a suitable fixed constant, $`h\ge H/1152-1`$ is past the onset. Take the same three-slot seed as in [the matching proof](matching.md#the-same-graphs-in-three-slots). By [the selector calculation, (2)](https://github.com/amcnamara/research-complexity/blob/db8c172b2c5edaf934468a652a146dfac86157b3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-tradeoff/selector.md#why-sharing-a-selector-works) the number of copies is at least $`N/(32m)\ge12\cdot2^q`$. In particular one group of slots can be shared by many selectors. Each selector-to-slot pair has its own bit. The clique uses one selector and a full set of compatible slots from a single group. Thus fixing the projection before seeing the coins is legitimate.

In the real basis (11) implies $`\log(s+2)+O(\log(h+2))=\Omega(h)`$, giving the $H$ term for large $H$. Each edge is essential to HC by planting an otherwise isolated threshold clique and deleting that edge. The same input pairs lift to K3. On each such pair a common draw answers both inputs correctly with probability at least $`1/3`$, hence reads that edge with at least this probability in its output cone. A fan-in-two circuit with $s$ gates has at most $`s+1`$ input nodes in that cone by counting wires. So $`s+1\ge N/3`$, proving the other term at every budget.

In the multislice basis apply [equation (3)](peeling.md#sharing-in-the-recursion) to the positive circuit in (11). The logarithm of the resulting real size is $`O((d+1)\log(s+h+2))`$, since the binomial coefficient counts weakly increasing lists of length $d$ including a padding symbol. This proves the second row, with the bounded $H$ case immediate after decreasing the constant. The fan-in-two support argument is inapplicable here.

At $`d=O(\log N)`$ the second row excludes every polynomial size if $`q\le\log N-2\log\log N-\omega(1)`$. For the first row one can replace the coefficient two by one. The latter budget already holds in the original Boolean basis. The extra conclusion concerns the gate types and the cost of an extracted vote. It does not increase the NOT exclusion for ordinary AND, OR and NOT circuits.
