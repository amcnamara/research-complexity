# One outside graph suffices for the remaining existence question

The upper bound in [the decoder](decoder.md) still needs a good signed computation. Here is a local test for that missing condition. It permits one incomplete entry depending on a distribution, with no selector for that distribution. It requires a price bound common to **all** of them. The outside graph can be fixed in advance, even across the different old weights. This strengthens the test of [TABLE (16)–(22)](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/forest.md) in a different direction from the [visible-role control](https://github.com/amcnamara/research-complexity/blob/5d4f7863ce58f98825ebe91c7fd48d45dbc98e54/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-forest/control.md).

## The test

Fix constants $`\gamma\gt0`$ and integer $`p\gt\max(2,2/\gamma)`$. At each sufficiently large **old** order $v$ take

```math
r=\binom v2,\quad V=v^p,\quad N=\binom V2,\quad
w=\lfloor N/2\rfloor,\quad g=\lceil\sqrt{\log_2 N}\rceil,\quad q=w+g .
```

Use the $`M=\lfloor V/2\rfloor`$ disjoint consecutive vertex pairs as matching $F$, pricing all of it. Let

```math
D=2\left\lfloor\frac{M}{2(r+1)\lceil\log_2 V\rceil}\right\rfloor,\qquad
b=\lfloor MN^{-\gamma}\rfloor .
\qquad (19)
```

Use $r$ data groups of size $D$ each, a reserve of size $D$, and $r$ dummy positions, all disjoint within $F$ in fixed order. Then

```math
(r+1)D+r=o(V),\qquad D/(r+g)\to\infty,\qquad
(r+g+2)b/D=O(r^2\log V\,N^{-\gamma})=o(1).
\qquad (20)
```

Use the layout below to fix **all other positions once**. Only the data matter to truth. The graph contains a $K$-clique precisely when the old native predicate holds on the $r$ threshold bits for at least $`D/2+1`$ highs in each respective data group. There are exactly $`w-rD/2-r`$ fixed highs.

For an old true word $x$ of weight $a$ take a random lift by placing $`D/2+x_i`$ uniform highs in data group $i$ independently, setting the first $`r-a`$ dummies high, and keeping the reserve low. This is true of weight $w$. For $`0\le a\le r`$ let $U$ be **any nonempty subset** of old true words of weight $a$.

Consider the following extra premise for fixed integers $`C,L\ge 0`$, every large $v$, every $a$ and every such $U$.

* There exists **one** signed entry of size at most $`N^C`$ on the matching, which may depend on $U$. It rejects every false word at weight $q$ in the fixed layout, with the fixed positions unchanged.
* For uniform $`x\in U`$ and its random lift the probability of a genuine proof with at most $b$ distinct matching negatives is at least $`N^{-L}`$. The entry is chosen before both draws. Charge the circuitry for any read and bypass rule. One may use [the count interface (8)](decoder.md#counts-acquired-once) for all its positive access, increasing $C$ if needed.

This test is equivalent, as a family existence statement, to positive polynomial answers at every native interval of span $`\lceil\sqrt{\log_2 r}\rceil`$, with one degree. Thus it is also equivalent to the [complete matching list](counts.md) at one central start per large order. The implications hold with the standing ordinary HC hypothesis and do not need to invoke it. Deriving this extra premise from ordinary size remains open.

## Place the graph before choosing any weight or entry

Use [the fixed forest placement](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/forest.md#lay-out-the-data-and-reserve). The verifier records for the thresholds have linear total length in $`rD`$, by balanced binary sums. Add records for a membership word on the old vertices, its size check at $`\lceil v/2\rceil`$ and the edge requirements, of total size $`O(r+v\log v)`$. Leave dummy and reserve positions ignored. The whole layout before filling uses $`o(V)`$ vertices by (20). Use one actual matching endpoint as a singleton and its partner as the value-one record of each used position. A fresh zero record permits any supplied subword. Consistency among gate records and the output requirement therefore realize exactly the threshold predicate by increasingness. No variable occurs at a second physical position.

Complete to $K$ parts by joined singletons. The $`V-K-o(V)`$ independent spare vertices can each meet one representative of each of $`K-2`$ parts, so cannot participate in a clique. Before filling even all variable highs give at most $`(1/4+o(1))N`$ links. With all variables low, the new singletons and available spare links alone reach $`(3/4-o(1))N`$. Set the required number of fixed ones, taking all ordering choices by fixed labels. The unused matching positions may have arbitrary fixed values as dictated by the layout. Everything outside $F$ is now frozen independently of $a,U$ and the entry. In particular the varying dummy count is **inside** $F$.

## Project one successful fraction without additive error

Fix $a,U$ and its entry. Define a distribution of positive substitutions independent of $x$. Within each data group mark a uniform position live, give it rails $`(x_i,0)`$ and choose $`D/2`$ other uniform positions high. In the reserve give $`a+g`$ uniform distinct positions rails $`(0,0)`$. Dummies are as in the lift. Everywhere else give genuine fixed rails. All draws in different groups are independent. A copy after this substitution is positive on the old variables.

For every false old word $y$ of weight at most $`a+g`$, the substituted positive graph has weight $`w-a+|y|`$. Raise exactly $`a+g-|y|`$ marked reserve positions. The thresholds are $y$, so the resulting graph is false of weight $q$. Its genuine rails dominate all supplied rails. **Every copy** rejects all such words. No soundness at an intermediate weight was used.

For fixed $`x\in U`$ the distribution of presented positive positions is exactly the random lift. Indeed every arrangement at the prescribed weight has the same number of choices for the marked position in each group. Given that lift, each live position is uniform among those with value $`x_i`$, independently across groups. The reserve marks are still uniform. For every successful lift choose a cheap proof from the lift **alone**, without using the marks. All its positive leaves survive. A lost negative must be a marked zero. Each data negative is marked with probability at most $`2/D`$ and each reserve negative with probability $`(a+g)/D`$. By (20) the conditional failure probability is at most

```math
(2+a+g)b/D\le 1/2 .
\qquad (21)
```

This loss multiplies the successful fraction, even if that fraction is much smaller than the right side of (21). Averaging over uniform $`x\in U`$ now gives a fixed positive copy accepting at least a $`1/(2N^L)`$ fraction of $U$. There is no union bound over proofs. [Mass.lean](Mass.lean) checks this finite averaging with the conditional survival estimate as input. [Finite tests](fiber.py) check the marking law and available slack.

## Pay for every entry that survives the reduction

Start with all old true words of weight $a$. Apply the premise again on each nonempty set of uncovered words. After at most

```math
J=\left\lceil 2N^L(r+1)\right\rceil
\qquad (22)
```

steps fewer than $`2^r e^{-(r+1)}\lt1`$ remain. Indeed each nonterminal step leaves a fraction at most $`1-1/(2N^L)`$. Use the OR of all resulting fixed positive copies. For an empty weight the constant zero suffices. For an interval of at most $`1+\lceil\sqrt{\log_2 r}\rceil`$ weights OR these answers over the starts $a$ in it. Each copy rejects all false inputs of the interval, even the ones below its own low weight. Size is at most $`(r+1)J(N^C+1)`$. Every chosen entry, weight and draw has now been charged. All parameters are polynomially related. The circuit does not receive $U$ or a winning-index oracle.

Conversely the positive band at the larger order starting at $w$ works on every lift with zero negative price and full upper rejection. Freezing positions gives the local test. The same band gives a complete matching answer at that order on **all** graphs, with (13) if desired. From a complete list with varying price subsets in one matching back to all positive bands use [TABLE (16)–(22)](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/forest.md#one-draw-of-the-wiring), allowing a polynomial change of order. For lists pricing the full matching with this budget at the displayed start and layout the forward premise also follows directly by averaging the winners. A list at a different start or on another matching need not work unchanged on this particular layout.

**Consequence for a counterexample.** If the family answer fails, for every fixed $`C,L`$ and every admissible fixed $`\gamma,p`$ there are arbitrarily large $v$ with one weight $a$ and one nonempty $U$ on this particular layout defeating all sound local entries of that price at the indicated success level. Dually a construction may work just on these laws. Covering all orientations in (3), or all graphs carrying visible roles under a separate filling, supplies no such guarantee for every $U$.
