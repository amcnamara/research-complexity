# Pointwise fractions at the critical address rate

CLOCK · [Decision](../../../../../../OBLIGATIONS.md) · [Counting](count.md) · [Loading](bank.md) · [Four counts](objects.md) · [Evidence](audit.md)

**The power threshold for direct copies is $2/3$, strictly.** For $`\alpha\gt2/3`$ the modified per-table hypothesis gives one charged deterministic pointwise estimator. At $`\alpha\le2/3`$ a finite counting obstruction excludes protection of all labels by their own copies, when at most one label uses each predicate and length. That obstruction leaves open the implication for unrestricted procedures. Both statements are candidate deductions pending review.

The reason for the threshold is the following estimate proved here for literal CLOCK tables. Let $`D(n)=(n\log_2 n)^{2/3}`$ and define $`\lambda=-\log_2 x\approx0.9238561`$ by $`x^3(1+x)=(1-x)^2`$, $`0\lt x\lt1`$. Among descriptions of at most $n$ bits the log count of distinct predicates on a word and an inclusive deadline is

```math
 \lambda n-\Theta(D(n)).
 \qquad (13)
```

[The upper bound](count.md) uses the first subsequent movement of each tape after a row. [The matching construction](bank.md) pays for every field, has polynomial listing and initialization, and loads an arbitrary address with a specified initial symbol. Its extra tapes can be left on blanks. The loss in (13) puts the equality case on the failure side of the **direct-copy** test. [Raw spellings](objects.md#raw-spellings) have a larger exponential rate.

## One hypothesis and one estimator

Use [the shell convention](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/forward.md#objects-and-quantifiers) and [the fraction convention](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#quantifiers). Fix positive rationals $`\eta,\alpha`$ with $`0\lt\lambda\eta\lt1`$ and $`0\lt\alpha\lt1`$. Write $`I_U=[U,2U)\cap\mathbb Z`$ for $`U=2^j`$. On $`(1^L,V)`$ suppose one deterministic procedure runs in $`2^{O(L+1)}`$ total time. On each sufficiently large shell and **each** valid table of at most $`\eta j`$ bits, use deadline

```math
 D_\eta(L)=2^{\lfloor(1+\eta)\log_2(L+1)\rfloor}.
```

A fraction at most $1/3$ requires zero. A fraction at least $2/3$ requires one. The number of wrong promised replies on the shell per table is at most

```math
 O\left(2^{\lambda\eta j-j^\alpha}\right).
 \qquad (14)
```

Allow either answer in between. Fractions count words once if any legal path accepts, starting at time zero and including the last tick. The time exponent, onset and error constant are common. No error locations, randomness, advice or uncharged preprocessing are supplied.

Assume $`\alpha\gt2/3`$. For $`r\in I_N`$ put $R=r+1$, $U=4N$, $`j=\log_2 U`$ and $`w=\lfloor j^\alpha/4\rfloor`$. Given $`(1^r,1^a,e)`$ the conclusion is one deterministic procedure with total time $`2^{O(R)}`$. For every sufficiently large $r$, simultaneously for every valid literal source $e$ and nonnegative integer $a$ in the indicated range, its dyadic output satisfies

```math
 k=|e|\le w,\qquad H=2^a\le R^{1+\eta/2},\qquad
 \left|\widehat p-p_e(r,a)\right|\le 2^{-w}.
 \qquad (15)
```

Here $`p_e(r,a)`$ is the fraction of $r$-bit words accepted through $H$. In particular both the source bits and precision bits can be $`\lfloor j^\beta\rfloor`$ for **any** fixed $`0\lt\beta\lt\alpha`$, for example $`\beta=(\alpha+2/3)/2`$. The sizes of the source and grid are charged independently. These are weaker budgets than constant positive multiples of $`\log_2 R`$.

## Buying repetitions without an exact real constant

Take a dyadic upper bracket $`x\le \xi_j\le x+j^{-2}`$ by bisection on the defining polynomial in $[1/2,3/4]$. For $`\eta=u_0/v_0`$ in positive integers choose the largest integer $`t_j\ge0`$ satisfying $`2^{v_0 t_j}\xi_j^{u_0 j}\le1`$. Then $`t_j=\lambda\eta j+O(1)`$ and $`t_j\le\lambda\eta j`$. Define

```math
 s=t_j-\lfloor 3j^\alpha/4\rfloor,\qquad Q=2^s,\qquad
 h=w+2,\quad q=2^h,\quad M=2q^2 .
 \qquad (16)
```

For large $j$ we have $`0\le s\le j-2`$, $Q=o(N)$, $`M=2^{o(j)}`$ and the budget (14) is $o(Q)$. Exact floors of rational powers use integer powers and binary search. No comparison at an uncertain real boundary is needed.

Use the [direct repetition positions](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/lengths.md#moving-the-test-within-the-allowed-unary-length). Let $`u=r\bmod Q`$, $`r_0=r-u`$. Use an unchanged table for all $Q$ calls at a given threshold $`1\le i\lt q`$.

```math
 L=4r_0+t,\quad 0\le t\lt Q,\qquad
 r=Q\lfloor L/(4Q)\rfloor+u .
 \qquad (17)
```

These are distinct lengths of $`I_U`$ because $Q$ divides $N$, $`N\le r_0`$ and $`r_0+Q\le2N`$. For each threshold the address consists of framed nonnegative integers $k,a,s,h$, the $k$ source bits verbatim, the $s$ bits of $u$ and the $h$ bits of $i$. Use width exactly as indicated, with leading zeros. The frame of a numeral $z$ is $`1^{|z|}0z`$, using a one-bit numeral for zero. The four integers are $O(j)$, so the whole length $b$ is bounded by

```math
 b\le s+k+h+O(\log j)
 \le\lambda\eta j-j^\alpha/4+O(\log j).
 \qquad (18)
```

The loader takes $`b/\lambda+O(D(b))`$ literal bits including the fixed interpreter and its passive fields. Since $`D(b)=O(D(j))=o(j^\alpha)`$, this fits $`\eta j`$ with one onset for all intended calls. This is the step where knowing only the [previous leading rate](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/shell.md#quantifiers-and-exponents) would be insufficient. No short source code or shared collection is needed.

## Distinguishing labels without changing the promised replies

For the active test, ignore six prefix bits. Use the next $r$ bits as a mask $X$, then $r+M-1$ bits as $Y$. The remaining number of ignored bits is

```math
 B_L=L-2r-M-5\ge 2j
 \qquad (19)
```

eventually by $`2Q+M+5+2j\le2N`$. This also gives $`b+1\le 2j`$ eventually by (18) and $`\lambda\eta\lt1`$.

Use [the overlapping-window sample](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#from-a-seed-population-to-forced-replies). For $`0\le l\lt M`$, word $l$ at position $v$ is $`X[v]\mathbin{\oplus}Y[l+v]`$, $`0\le v\lt r`$. The active event requires at least $`iM/q=2iq`$ indices having an accepting path of $e$ through $H$. Equal words count at different indices. Every sampled word is uniform and each pair is independent. For prescribed words at $`l\lt l'`$, choose the first $l'$ bits of $Y$ freely. In order, $`Y[l'+v]`$ is forced by $`Y[l+v]`$ and the two prescribed bits, and $`X[v]`$ is then forced. The unused suffix remains free. Hence the sample fraction has mean $`p=p_e(r,a)`$ and variance at most $1/(4M)$. Deviation at least $1/q$ has probability at most $`q^2/(4M)=1/8`$. Thus the active fraction $f$ satisfies

```math
 p\le(i-1)/q\ \Longrightarrow\ f\le1/8,\qquad
 p\ge(i+1)/q\ \Longrightarrow\ f\ge7/8 .
 \qquad (20)
```

A plain copy of the same threshold behavior for different labels could coincide even with different source descriptions. Use the following variation of [the prefix split](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/shell.md#keeping-the-promises-when-only-half-the-words-load) to keep the slot rule literal.

* Accept on `10` and reject on `11`.
* On first bit zero, start the known-symbol loader with input head at zero. On six initial zeros use a tag. Interpret a leading one followed by the entire loaded address as the integer $z$. Accept exactly when the $L-6$ suffix bits as an integer are less than $z$. This has exactly $z$ successes.
* On the other 31 six-bit prefixes with first bit zero, run the active test.

Let $`Z=2^{L-6}`$ and let $A=fZ$ be the integer count for one active prefix. The exact number of accepted words is

```math
 16Z+31A+z.
 \qquad (21)
```

Relative to $1/4+f/2$, at most $1/64$ of the population changes. The two cases in (20) consequently give at most $`21/64\lt1/3`$ and at least $`43/64\gt2/3`$ respectively. This proves the promises. Moreover both $Z$ and $A$ are divisible by $`2^{2j}`$ by (19), while $`0\lt z\lt 2^{2j}`$. The residue of (21) determines the entire address. At fixed $L$ the shell fixes $j$, so (17) also recovers the original $r$. Distinct labels $`(r,e,a,i)`$ using the same length thus have different **actual fractions**, hence different predicates even at that deadline. The estimator sees only a reply bit. It never tries to read this residue.


## Common time and onset

The fixed interpreter scans and counts the external length, recovers $r$ using (17), and computes the parameters. The tag needs only a flag for an earlier one and the most recent $b+1$ bits. Each active branch goes through the $M$ indices, selects exactly $2iq$ of them and requires a legal accepting history for every selected index. It forms each selected word by sequential passes over the mask and the indicated window. A branch exists precisely for the active event.

Use [one shared row list per selected word](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#one-shared-row-sequence). The control guesses whole rows in state order, checking the accepting halt before rejecting at the bound. It replays that **same** list separately for each of the at most $k$ source tapes. On each replay use $R+H$ physical blocks of $`k+O(1)`$ symbols with an origin flag. Initialize from the selected word on the first tape and from blank on every other tape. Check each read, write and move, including any left exit on the final tick. Initial acceptance and acceptance at $H$ both count. All projections are required on the one history. As in [the sweep estimate](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#charging-the-sweeps), advancing through the list and moving one block is local. Initialization, clearing and rewinding use sequential sweeps. The outer length is $`L=\Theta(R)`$. Counters have $O(j)$ bits and table access, field operations and block work per position are polynomial in $j$.

Including listing expenses separately in the deterministic procedure, every physical branch of the test on a queried input costs at most

```math
 j^{O(1)}+(M+1)(R+H)j^{O(1)}
 \le R^{1+\eta/2+o(1)}
 =o(R^{1+\eta}).
 \qquad (22)
```

The subpolynomial factor uses $`\alpha\lt1`$. Thus every check finishes within $`D_\eta(L)\ge (L+1)^{1+\eta}/2`$ eventually. This proves (21) at the **actual** deadline despite the different lengths. The bound covers failed proposals and rejected histories as well. The continuation is fixed and uses only the stipulated passive triples on the bank tapes.

At a forced threshold there are at most (14) errors among its $Q$ distinct copies. This is $o(Q)$, so a strict majority gives the required bit. The error constant is common, and we use a separate majority for each table. No multiplication of its error bound by the number of labels is needed. Let $v$ be the last threshold voting one, or zero if none. Return $v/q$. For $v\gt0$ the vote implies $`p\gt(v-1)/q`$. For $`v+1\lt q`$ the following zero gives $`p\lt(v+2)/q`$. Use $`0\le p\le1`$ at the ends. The absolute error is at most $`2/q\le2^{-w}`$, even for nonmonotone intermediate votes.

All scans following the first unary length may be cut off outside the stated ranges. Include default answers for small or invalid inputs and failed explicit fit tests such as (19), address width and literal length. The procedure requires no knowledge of the asymptotic onset or error constant. Each table is listed in polynomial time in $j$ and each length is below $8N$. Writing, making and reading all $`Q(q-1)=2^{O(j)}`$ calls, including the full cost of the premise procedure, therefore costs $`2^{O(R)}`$ total time. This is one deterministic estimator, with a single exponent and correctness onset over all the input ranges of (15).

## Failure for individual copies only

Use the [direct protection model](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/lengths.md#limitation-of-direct-repetition) with $N$ independent bit labels and lengths $`L\le CN`$ for fixed $C$. Require at most one label for a given **predicate and length**, even across several spellings. Copies report that label's bit. A label must be recoverable from its own copies despite arbitrary edits to at most

```math
 E_j=\left\lfloor 2^{\lambda\eta j-j^\alpha}\right\rfloor
```

replies per eligible table in each shell $`I_{2^j}`$. Fixing this particular constant is sufficient for a necessary condition. Repeated readings give no extra slots. Eligibility is the literal length cap $`\eta j`$. This is an abstract finite protection requirement. In the construction above the copies carry the threshold bit whenever it is forced. Unforced thresholds impose no correctness constraint on the copies.

For each label some predicate class in some shell must cover more than $`E_j`$ distinct lengths for that label. Otherwise all its copies can be erased by making the same edits across spellings of each predicate, within every individual budget. In one shell each predicate can serve in this way for at most $`2^j/(E_j+1)`$ labels by disjointness. By (13) the total number served in shell $j$ is at most

```math
 P(\lfloor\eta j\rfloor)\frac{2^j}{E_j+1}
 \le 2^{j+j^\alpha-\Omega((j\log j)^{2/3})}.
 \qquad (23)
```

For $`\alpha\le2/3`$ this is $`o(2^j)`$, including equality. Summing over $`2^j\le CN`$ gives $o(N)$ by bounding the tail with an arbitrarily small multiple of the geometric sum. The finitely many short shells contribute a constant. Thus the full set of labels cannot be protected. The use of semantic slots matters. Counting only [literal spellings](objects.md) would leave slack exponential in $j$.

At the finer scale, (23) still excludes a saving $`cD(j)`$ in the exponent of (14) for a sufficiently small fixed $`c\gt0`$. Conversely a sufficiently large fixed multiple of $D(j)$ suffices by the same proof of (18), using that saving in place of $`j^\alpha`$ in the widths. For effective widths one can use $`(j\lceil\log_2 j\rceil)^{2/3}`$ with a slightly smaller rational coefficient. This determines the order of the required saving in this model. The best constant is open here.

The counting argument imposes a condition on individual-copy layouts. It neither constructs efficient edits nor rules out computations that combine different labels, infer an answer directly or exploit other regularities of real fractions. The positive implication assumes the per-table gap procedure. Neither the existence of that procedure nor a bound on arbitrary deterministic balance decisions follows here.
