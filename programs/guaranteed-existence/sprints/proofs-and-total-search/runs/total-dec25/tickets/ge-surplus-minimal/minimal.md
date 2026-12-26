# A linear real price on indispensable triples

[Surplus obligation](../../../../../../OBLIGATIONS.md) · [Private assignments and query images](minimal.py) · [First failure and counts](Chain.lean)

**Claim.** For every sufficiently large $n$ there exists a deletion-minimal unsatisfiable formula with $`N=12795n`$ Boolean inputs and $`17060n`$ clauses. Every clause has three distinct variables, and every input occurs **exactly four times**. On this same formula the minimum absolute real mass is $`\Theta(N)`$, whereas unrestricted real support and integer mass both have minimum $`2^{\Theta(N)}`$.

Use the following pointwise model throughout. A violation is the conjunction fixing the literals of one clause false. A mask extends a violation by any further tests on the inputs, with both polarities allowed. One finite list of scalar multiples of masks must sum to one at **every** Boolean input. Charge distinct nonzero masks after merging, the sum of absolute coefficients, and the maximum number of bits tested including the violation. Degree is unrestricted. There are no proof extensions or side conditions on the inputs.

## The starting formula and the transfer

Use $S$ from [the sparse graph construction](../ge-surplus-short/projection.md) and [its price](../ge-surplus-short/prices.md) at `836dd4cdfa208ee1641b7ca123adbd87dbaae9e5`. There are $`2n`$ rows with three neighbors each and $n$ holes with six neighbors each. Use one input per edge. Each row needs a mark, and any two marks sharing an endpoint are forbidden. The graph has more than $`7k/4`$ neighbors for any $k$ rows with $`1\le k\le\lfloor 2^{-48}n\rfloor`$. Existence is nonuniform.

The earlier argument gives every identity over any field support $`2^{\Omega(n)}`$ and degree $`\Omega(n)`$. It uses [Mikša and Nordström, Theorems 2.3 and 5.8](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=38) on the graph clauses with functionality and no onto requirement, and [Braulov, Filmus and Smal, v1, Lemma 3.1(a)](https://arxiv.org/pdf/2612.37676v1#page=10) to price formalization with arbitrary field coefficients. The explicit rational vector of [equations (7)–(10)](../ge-surplus-short/prices.md) has mass $`O(\sqrt n)`$, support $`O(n2^n)`$, and a common denominator dividing $`\mathrm{lcm}(1,\ldots,2n)`$.

Here is a more general preservation statement used below. Start with an unsatisfiable list of $`m\ge2`$ clauses of width two or three on $`v_0`$ used variables, with distinct variables in each clause and occurrence at most a fixed constant. Write $`\ell`$ for total occurrences. The transformation produces a minimal exact-three formula of size linear in $m$, with every input occurring four times.

* Each final coordinate can be filled by a constant or signed starting coordinate. Under this **one simultaneous filling**, every violation becomes zero or a starting violation. A mask testing any joint pattern of new and old bits therefore becomes zero or a legal starting mask. Restriction, deletion of contradictions and merging cannot increase support, degree or mass. Integrality is preserved.
* A starting list of mass $L$ and support $J$ gives a list of mass $`O(m+L)`$ and support $`O(m+J)`$, with coefficients copied up to sign or new signed units before collection. This holds for wide terms. We allow linear degree in the new number of inputs.

We give the separate arguments for minimality, filling and price. Earlier project constructions used in the transfer are identified at each step.

## First make all sources indispensable

Use the [two switches](../ge-unary-minimal/guard.md) at `6a9daa7b5e29d9ffd791c66f6cf7daa9588540e0`. Write $`R_i`$ for the violation of starting clause $i$, and use a bar for a complemented bit. Introduce $`a,b,h`$ and pairs $`g_i,y_i`$. Put $`y_{m+1}=\bar y_1`$ by convention. Define $`D_i^+=y_i\bar y_{i+1}`$ and $`D_i^-=\bar y_i y_{i+1}`$. With independent signs $`e,f`$ and $`x^+=x`$, $`x^-=\bar x`$, use one clause forbidding each pattern in the table.

| Case | Violation | Range |
|---|---|---|
| Both switches off | $`\bar a\bar b`$ | once |
| Main | $`ag_iR_i`$ | every $i$ |
| Test | $`a\bar b g_i\bar r`$ | every literal $r$ in $`R_i`$ |
| Selection | $`aD_i^e\bar g_i`$ | both signs |
| Equality | $`bg_i^f h^{-f}`$ | both signs |
| Selected agreement | $`\bar a bD_i^e g_i^f h^f`$ | all four sign pairs |

Some jump occurs because the endpoints differ. At $`00`$ the first clause fails. At $`10`$ a jump forces its guard on, then the tests force the main violation. At $`01`$ a jump forbids agreement while the equality clauses require it. At $`11`$ all guards equal $h$ and some guard is on, so the starting contradiction applies.

For a private witness, realize a unique jump of either orientation at $i$ by the word constant through $i$ and complemented thereafter. At $`00`$ only the first clause fails. At $`10`$ take all guards zero to isolate selection. With only $`g_i`$ on, realize $`R_i`$ to isolate its main or change just one required bit of $`R_i`$ to isolate that test. At $`01`$ give all guards and $h$ a prescribed common value to isolate the selected agreement. Flip just $`g_i`$ to isolate either orientation of the equality clause by choosing the common value. These assignments work even on originally redundant clauses. Setting every new input to one instead kills every non-main violation and recovers the old formula.

For the upper list put

```math
s_i=(y_1-\bar y_1)(D_i^+-D_i^-),\qquad
\sum_i s_i=(2y_1-1)(y_1-y_{m+1})=1 . \qquad (1)
```

Use each switch pattern as a guard on its own expansion. At $`00`$ the unit contribution is immediate. At $`10`$ expand $`\sum_i s_i`$ on $`g_i`$, using selection if off and otherwise the first mismatch in $`R_i`$ or its main violation. At $`01`$ expand it on the four values of $`g_i,h`$ using equality or selected agreement. For $`11`$ write the starting identity as $`\sum_t c_t W_t=1`$ with source $`i(t)`$ per term. Use

```math
\sum_i s_i(\bar g_i+g_i\bar h-\bar g_i h)
+\sum_t c_t W_t(g_{i(t)}+\bar g_{i(t)}h-g_{i(t)}\bar h).
\qquad (2)
```

The two parentheses equal $`\bar h`$ and $h$. Every summand extends selection, equality or a main violation on this switch pattern. This pays $`O(m)`$ signed units and at most three copies per starting term. Multiple jumps cost nothing extra beyond (1).

### Exact triples without losing the restriction

Follow the [split rule](../ge-unary-minimal/regular.md) at `ee30ee3b520b1e54ab72b234a6e374dee33a4244`. Use both values of one fresh pad for the binary clause, and leave triples alone. For a longer violation of length $r$ form $`r-2`$ successive blocks $`U_j`$ of its tests, with two in the first and last and one in each other block. Forbid $`z_{j-1}\bar z_j U_j`$ with endpoints fixed by convention to $`z_0=1,z_{r-2}=0`$ and $`r-3`$ new inputs.

A false old clause forces a descent. Each upper term splits by the **first** zero, using all preceding ones as guards, or by its pad. This costs at most four copies. To isolate any new triple, take the old private witness and choose its group's only descent there. Choose the unique descent in every satisfied group at a block with a mismatching bit. Pads can likewise isolate either sign.

When filling from the starting input, non-main groups have a pinned mismatch, so take a single descent there. For a main with two old tests $`u,v`$ use blocks $`(u,a),(g_i,v)`$. For three old tests $`u,v,w`$ use $`(u,a),(g_i),(v,w)`$. Set every internal split bit to $u$. Then only the last violation can survive and it equals the starting violation. Pads can be fixed.

Write $H$ for this minimal exact-triple formula. Each old occurrence contributes to a main and a test. The only variables that may have unbounded incidence are $`a,b,h`$. The guards have at most twelve uses each, the jump bits at most twelve and split or pad bits two. For $S$ the old inputs now occur sixteen times. Counting each split gives

```math
\begin{aligned}
M&=2+22m+3\ell &&\text{triples},\\[0pt]
v&=v_0+15m+2\ell+4 &&\text{inputs}.
\end{aligned} \qquad (3)
```

Indeed the main, test, selection, equality and selected agreement groups contribute $`\ell,2\ell,4m,2m,16m`$ triples respectively in addition to the two padded clauses. The extra split and pad inputs beyond the switches are $`1+(\ell-m)+\ell+2m+12m`$. For $S$ we have $`(m,\ell,v_0)=(23n,48n,6n)`$, giving $`M=650n+2`$ and $`v=447n+4`$.

## One directed chain per sign

We now change the copy step. Keep every input $x$ of $H$ as a representative. For each value $b$ group the occurrences falsified by $`x=b`$. Both groups are nonempty. Indeed a pure literal could satisfy all its clauses after satisfying the proper subfamily obtained by deleting them.

Order each group arbitrarily. In violation notation replace its successive tests by

```math
p_1=[x=b],\ p_2,\ldots,p_k,\qquad
p_j\ \Longrightarrow\ p_{j+1}\quad(1\le j\lt k). \qquad (4)
```

Only $`p_2,\ldots,p_k`$ cost new inputs. The copied triples use exactly one position per original occurrence. If the representative falsifies a clause, all three of its copied tests are forced true by the chains. For the reverse filling set every copy to its first test, a signed literal. This satisfies all links and projects the copied violations exactly.

**Private assignments.** A private witness for any clause of $H$ extends by that filling to isolate the copied triple. For the link entering position $j$, start with the private witness of the old clause using position $j$. The first test is true. Fill the chain by ones before $j$ and zeros from $j$ onward. Only the designated implication fails. All changed tests were true and become false, so the old violated clause is repaired and no new violation is created. The other sign chain is unchanged. This is why separating the two signs matters.

For each link $`p\Rightarrow q`$ use $`\neg p\lor q\lor\neg t`$ plus the following [Berman–Karpinski–Scott enforcer, §2.1](https://theory.cs.uni-bonn.de/ftp/reports/cs-reports/2003/85249-CS.pdf#page=3), on private inputs $`t,A,B,C,D`$.

```math
\begin{array}{lll}
(t\lor A\lor\neg B)&(A\lor B\lor\neg C)&(B\lor C\lor\neg D)\\[0pt]
(B\lor C\lor D)&(t\lor\neg A\lor\neg D)&(t\lor\neg A\lor D)
\end{array} \qquad (5)
```

All ones work. At $`t=0`$ the last two force $`A=0`$, then $`B=C=0`$, giving a conflict on $D$. A broken link with all enforcers one isolates its padded clause. To isolate an enforcer clause, retain that same break, turn off its $t$, and use the corresponding word for $`A,B,C,D`$ in row order,

```math
0100,\quad 0010,\quad 0001,\quad 0000,\quad 1011,\quad 1010 .
```

This disables the padded implication and violates only the desired clause. The restriction uses constant ones here.

Each representative has two direct uses and at most two outgoing links. Each other chain position has its copied occurrence, one incoming and at most one outgoing link. Enforcer counts including the padded implication are $`4,4,4,3,4`$ in the displayed input order. Hence all counts are between two and four.

### Filling every deficit

Use the [deficit replacement](../ge-unary-minimal/regular.md#fill-one-missing-occurrence) of the same pinned calculation. For a clause with literal **truth** values $`X,Y,Z`$ in which the variable of $X$ is deficient, introduce two fresh bits $`u,w`$. On their four words $`00,01,10,11`$ require respectively $`Z,Y,X,X`$, one triple per requirement. Only the variable of $X$ gains one occurrence and both new bits have four. When the old clause is false the chosen word isolates exactly its prescribed failure. When it is true the filling $`u=X,w=Y`$ works. Under that same signed substitution only the $`00`$ violation can survive and becomes the old violation. Applying this repeatedly gives a private assignment for every descendant and a simultaneous signed filling in creation order. A term based on a replaced violation partitions on all four words. There are at most six replacements across descendants of an original triple, since only its three old variables have deficits, each at most two.

There are $`e=3M-2v`$ links. Before filling deficits the count is $`v+6e`$ inputs and $`M+7e`$ clauses. The number of missing occurrences is $`f=4(v+6e)-3(M+7e)`$. Hence the final counts are

```math
N=v+6e+2f=30M-15v,\qquad
M+7e+3f=4N/3 . \qquad (6)
```

In particular the full construction from $S$ has the stated input and clause counts. Every clause is indispensable and every variable occurs exactly four times. Cap three would permit a satisfying assignment by Hall's theorem, since every subfamily of triples would touch at least its number of variables.

## Pay for the first broken link just once

It remains to lift the real vector on arbitrary new inputs. The reverse filling alone would justify no upper bound. A path with bits $`1,0,1,0`$ exhibits two failures. Summing all link violations would already overpay there. Conversely, using only the last copy leaves a term without its intended copied source when the chain first drops and stays zero.

For a word $`q_1,\ldots,q_k`$ with preceding bit fixed to one, use the partition

```math
1=\sum_{j=1}^k\left(\prod_{i\lt j}q_i\right)(1-q_j)
 +\prod_{i=1}^k q_i . \qquad (7)
```

Concatenate any paths whose first tests are forced true, omitting those first tests. At a path boundary the first zero is still a genuine failed implication because that path starts at a true representative test. Each broken implication costs at most seventeen positive masks. Use its padded clause at $`t=1`$. At $`t=0`$ split on the sixteen words in (5), choosing one failed clause for each word. These operations hold pointwise even for several false enforcers.

1. Partition by the eight values of $`a,b,h`$. In each case concatenate the three chains for their **triggered signs**. Apply (7) **once for the whole list**. The failure terms give legal contributions of total mass $`O(M)`$. Keep the all-ones prefix as a guard on the remaining identity on representatives. The opposite sign chains can be arbitrary.
2. In each surviving case take every term of the identity for $H$, keeping all its representative literals. If consistent with the case, the source's switch tests have their needed copies true. For each other position of its source triple, take the chain prefix through that occurrence, omitting the first test as above. The latter test is already forced true by the source. Apply (7) to the concatenation. Each failure has an implication or enforcer source and the final case has the copied source. These paths have bounded length. No other literal, even on a very wide mask, needs to move.
3. Expand only the selected sources through the deficit replacements. Every term has boundedly many descendants. The guards are retained and all coefficients are unchanged on the descendants.

Thus the new sum on every input equals the sum of the eight case indicators. Each pre-existing term costs a constant number of copies. Copying a long path separately for every occurrence of a frequent variable could cost quadratically many terms even for the switch corrections. The shared tests in step 1 are affordable because there are just three such variables. They can have linear degree.

## Optimal orders and scope

Choose one source per surviving mask. On any private witness all contributing masks have that clause as their only possible source. For different clauses these groups are disjoint. Each group needs absolute mass at least one, so every real list costs at least $`4N/3`$. The upper transfer gives $`O(N)`$ on the explicit sparse-board vector. The composed literal filling transfers the exponential support lower bound at **all** degrees, along with degree $`\Omega(n)=\Omega(N)`$. An integer vector pays at least its support. Partitioning by full assignments gives an integer upper of $`2^N`$ positive units. Consequently

```math
T_{\mathbb R}=\Theta(N),\qquad
J_{\mathbb R},\,J_{\mathbb Z},\,T_{\mathbb Z}\ \text{are each}\ 2^{\Theta(N)} .
\qquad (8)
```

Here $T$ denotes minimum absolute mass and $J$ minimum merged support. Minimum feasible degree is linear. The real construction uses $`O(n2^n)`$ terms, a common denominator with $`O(n)`$ bits, and merged peak at most its $`O(n)`$ mass. Individual numerators therefore also take $`O(n)`$ bits. A ternary mask needs $`O(N)`$ bits. Given the graph, the transformation of clauses uses a linear number of local replacements, and the rational list can be enumerated and collected in $`2^{O(n)}`$ bit operations. For any polynomial-mass rational list with support at least $`2^{cN}`$, at most $`\mathrm{poly}(N)2^{cN/2}`$ entries can have magnitude at least $`2^{-cN/2}`$. Exponentially many reduced denominators therefore require $`\Omega(N)`$ bits each. This gives no polynomial-size binary proof and no separation for polynomial simulation measured in that proof length.
