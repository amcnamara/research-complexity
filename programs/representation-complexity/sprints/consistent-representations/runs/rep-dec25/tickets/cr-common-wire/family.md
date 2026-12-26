# Majority, a shared query and the price of copying a proof table

Here the two choices at the last product in [the conversion](transfer.md) are both needed for small tables in that construction. The language is forced even if one tries to choose a cheaper set of sound proofs. A single shared table of each kind suffices. A direct redesign of the answer costs linear size. Thus the exponential effects below distinguish ways of making local descriptions consistent.

## One exact family

Let $`m\ge1`$. At each position $`i=1,\ldots,m`$ take four cell bits $`x_{ibc}`$ in a two-by-two square, two markers $`a_{ib}`$ and two query bits $`y_{ib}`$, where $`b,c\in\{0,1\}`$. Include four further bits $`e_{b0},e_{b1}`$. All $`n=8m+4`$ bits are independent inputs. Let $G$ test weight at least $`k=n/2=4m+2`$ on all the bits. Write juxtaposition for AND. Define

```math
\begin{aligned}
r_{ib}&=x_{ib0}x_{ib1}, & s_{ic}&=x_{i0c}x_{i1c}, & v_{ib}&=a_{ib}y_{ib},\\[0pt]
L&=\bigwedge_i\bigvee_b a_{ib}r_{ib}, &
W&=\bigwedge_i\bigvee_c s_{ic}, & V_b&=\bigvee_i v_{ib},\\[0pt]
R&=W(V_0\lor V_1), & D&=LR, & U_b&=\bigvee_i v_{ib}r_{ib},\\[0pt]
C_b&= V_{1-b}\lor U_b\lor e_{b0}\lor e_{b1}.
\end{aligned}
```

Use exactly one NOT, $`z=\neg G`$. The supplied deterministic circuit and the positive answer are

```math
H(z)=D(z\lor GC_0)(z\lor GC_1),
\qquad f=DC_0 C_1. \qquad (10)
```

Both consumers use the very same $z$. At high weight (10) is immediate. At low weight an enabled proof of $D$ picks one marked row per position, one column per position and one query $`(j,b)`$ with its marker. The union of row and column has exactly three cells at each position. The rows also contribute $m$ markers and the query contributes one query bit. This already totals $`4m+1`$. The query marker must coincide with the selected row's marker, or the word would be high. Thus $`U_b=V_b=1`$, making both $C$ tests true.

More precisely, write $`\alpha,\beta`$ for the strings of row and column choices. The support of such a proof has size $`k-1`$ if $`\alpha_j=b`$ and $k$ otherwise. Each smaller support is pivotal, since $`H(0)=0,H(1)=1`$. Each larger support has exactly one query, and $`C_b=0`$ because the requested row is missing a cell. Hence $`f=0`$ there. Each of these mismatches makes the corresponding consumer sensitive even with the other input held at its legal zero. No common constant works.

The three occupied cells identify the chosen row and column at each position. Together with the sole query they identify the proof. In particular each low support is a minterm with just one enabled proof in the indicated binary syntax for $D$. There are $`m4^m`$ such supports. **Any** sound language of these proofs covering every pivotal positive must take precisely the matches. A mismatch would accept its own false support. The default language (6) is forced.

## Binary price under full redesign

Take each displayed AND or OR of $d$ terms at cost $`d-1`$. Share each named subcomputation. The cost of $L$ is $`6m-1`$, of $W$ is $`4m-1`$ and of $`V_0\lor V_1`$ is $`4m-1`$. With two further ANDs this gives $`14m-1`$ gates for $D$. Both $U$ tests together with the two $C$ tests add $`4m+4`$. Six binary gates implement the remaining operations in $H$. Implement $G$ in $`g\le2nk`$ gates by the positive threshold recurrence on prefixes, updating level $j$ by OR of its previous value and the current bit AND the previous level $`j-1`$.

Thus one supplied circuit has $`B=g+18m+9`$ binary gates and one NOT. Direct redesign gives

```math
8m+3\le B_0(f)\le18m+5. \qquad (11)
```

Every cell, marker and query is used in a low minterm. Each extra bit can repair a mismatch with its own $b$ at high weight. All inputs are essential, so connecting them to one output requires at least $`n-1`$ binary gates by counting edges in the connected ancestor graph, even with unary gates. There is also a one-wire solution. The proof table answer is $`J=D(U_0\lor U_1)`$ since an enabled match can use its requested row, the other rows independently and any available columns. The test $`U_0\lor U_1`$ alone suffices when fed back to both consumers, for one additional OR on existing wires. The general table bound applies without this simplification.

## The two matrices

Consider the gate $L$ in $`D=LR`$. A proof is $`\alpha`$. A context specifies $`(\beta,j,b)`$. Its acceptance bit is $`[\alpha_j=b]`$. Each row has the same size and they are all distinct. Columns are the $2m$ distinct literal tests, also of equal size. At $R$ the matrix is transposed. Consequently

```math
r_L=c_R=2^m,\qquad c_L=r_R=2m. \qquad (12)
```

Here the letters $`r,c`$ with **gate** subscripts count prime rows and columns. Uniform rows or uniform columns need exponential width. A single physical table at each gate suffices at width **exactly** $2m$ with the mixed rule.

* On the right use rows. In $W$ the choice of column never affects the answer in any fixed context. In the remaining query gates at most $2m$ tests are possible, and at $R$ the column choices remain irrelevant.
* On the left use columns at the row-choice ORs and at their product gates. Below the ORs use rows. For any partial product on indices $I$, a context can accept everything, nothing, or test one choice in $I$. Each literal test occurs. The full column is the union of two complementary tests. Hence the $`2|I|`$ tests are precisely the primes. At a binary product each such test requires a single child test and the full other child, a union of two rectangles of prime columns. This verifies (8), including balanced products.
* At the root use (9) with the row side on the right. A single column suffices.

This argument uses a different choice **at different gates**, with all contexts of each gate sharing one representation. The width lower bound within this rule follows at $L$ alone. Equation (11) specifies the separate unrestricted price.

## A sharp count when copying is allowed

Distribute just the query disjunction. Use $`W\land\bigvee_{j,b}(L\land v_{jb})`$ for the proof DAG. Now $L$ has $2m$ uses. Each use alone has one prime row at $L$ because the query is fixed. Pooling all uses gives (12) at $L$ again. The change in binary price for the producer with one $L$ is $`2m-1`$ extra ANDs. The query OR has the same binary cost.

Consider the precise restriction of allocating those uses among physical copies of the entire $L$, using only row tables. A copy with $d$ positions queried at both values and $e$ at a single value, $`2d+e\ge1`$, needs

```math
r(d,e)=
\begin{cases}
e & d=0,\\[0pt]
2^d(e+1) & d\ge1
\end{cases} \qquad (13)
```

prime rows at its output. Indeed on the paired positions every row specifies one answer at each position. Distinct such patterns are incomparable even after adjoining singleton answers. Within a pattern all subsets of the $e$ singleton answers occur. The base pattern, when nonempty, and each extension by just one singleton are exactly the primes. Repeated contexts from $W$ do not change inclusion.

Since $`r(d,e)\ge2d+e`$, for $`1\le w\le m`$ the exact number of copies at width $w$ is $`\lceil2m/w\rceil`$. List all zero queries by increasing index followed by all one queries in the same order. Split into consecutive chunks of size at most $w$. No chunk contains both values at a position. At an internal product on an index set $I$ in a copy, queries outside $I$ contribute the same fixed part to every row. The primes number at most the inside query count plus one if an outside query exists. This stays within $w$. Single-proof gates need at most one row. Above the copies, a tagged query either succeeds or fails independently of the $W$ context, so one prime row suffices. For $`m\lt w\lt 2^m`$ two copies are optimal by (12), and at $`w\ge 2^m`$ one suffices.

With $t$ copies the syntax costs $`14m-1+(2m-1)+(t-1)(6m-1)`$ binary gates. The table construction charges this **entire** size times at most $`w^2+w^3`$ for $J$. Copying only the table output while leaving the old contexts at its descendants is outside the specified allocation rule. The mixed construction and (11) show the limit of drawing conclusions about arbitrary circuits from (13).

## A separate additive control

For the supplied $D$ consider [the additive proof test (11)](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/weights.md) at `cff622e60b41ac41628b751006e6e8e565b87f5c`. A nonnegative price vector charges leaf occurrences with multiplicity and must place the proof strictly below the minimum price of a $k$-set. The **exact** menu size for the low minterms here is $`2^m`$.

For a low support $P$ let $E$ be its repeated labels. These are the $m$ row-column intersections and the query marker, each used twice. Comparing against $`P\cup\{q\}`$ gives $`\sum_{i\in E}w_i\lt w_q`$ for every absent label $q$. Fix query position one, range over $`\alpha=\beta`$ and take the matching query. Where two strings differ, the repeated diagonal cell of each is absent from the other. The two strict inequalities are incompatible. Conversely, for each row string make its $2m$ row cells and $m$ markers free, pricing everything else at one. Every corresponding low proof pays $`m+1`$, while a $k$-set costs at least $`m+2`$.

At the $`L,R`$ cut even the [grouping test](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-formula/repetition.md) at `9ab91777f9bd4f590d6082e68868bc50ed41b6b4` needs $`m+1`$ crossing groups when restricted to $`k-1`$ total groups on these proofs. There are already $`k-1`$ distinct labels, so no label can split. Both controls concern the given positive syntax. The mixed test depends on which changes of proof can affect the final guard, even when many individual labels repeat.
