# Unary decisions and the first accepted word

**Yes to both questions at one recursive oracle.** A unary answer can be stored for every fixed machine at a much smaller cost than the list of least words. The difference survives allowing time exponential in a quadratic for the list entries.

For the basic proof use [the summary count](summaries.md) with width one and then the stages below. For the stronger single example take [the quantitative widths and advice rule](advice.md) and [the short witnesses](short.md) together. The [width boundary](width.md) and [order of choices](order.md) specify the limits of this strengthening.

See also the [two older oracles and graph scope](controls.md), [parallel result and published sources](prior.md) and [verification record](verification.md).

## Statement

Use the [charged membership model](https://github.com/amcnamara/research-complexity/blob/eaa4402520b36eeb742822d662dc4bb589f2e7fb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-prescribed/oracle.md#a-common-encoding) throughout. Put $`r(h)=(h+1)^2`$. Write $`\mathrm E^A`$ and $`\mathrm{NE}^A`$ for deterministic and nondeterministic $`2^{O(h+1)}`$ time with oracle $A$, respectively. The unary string for length zero is empty. At length $h$ use the lexicographic order on **all** $h$-bit words, including leading zeros. An output is the whole word or a separate absence flag.

There is a single recursive $A$ with the following properties.

1. Every unary $`\mathrm{NE}^A`$ language has a deterministic $A$-algorithm running in $`2^{O((h+1)\log_2(h+2))}`$ time on $`1^h`$. In particular the requested quadratic exponent suffices.
2. There is a binary $`L\in\mathrm{NE}^A`$ with at most one word per length. Its unary projection
```math
U=\{1^h:\exists x\in L,\ |x|=h\}
```
is in $`\mathrm{NE}^A\setminus\mathrm E^A`$.
3. No deterministic $A$-transducer on $`1^h`$ returns the first word for $L$ or absence in time $`2^{O(r(h))}`$. In fact, every such transducer fails infinitely often **on lengths with a word**, even with advice of length at most $`\lfloor (1-\epsilon)h\rfloor`$ for any fixed $`0\lt\epsilon\le1`$. The advice strings may be chosen independently at each length.

The algorithms in item 1 can depend on the fixed machine. The two lower bounds cover every algorithm and every constant in the respective exponent. The oracle can also give the [two stronger unary simulations](summaries.md) simultaneously, for **any one preselected pair** $a,w$ as there. In that generalization replace the exponent in item 1 by $`O(a(h))`$. In particular, unary deterministic space $`2^{O(r(h))}`$ computations with at most a prescribed sublinear number of output bits can be simulated in deterministic time $`2^{O(r(h))}`$. All decisions, summaries, nondeterministic guesses, queries and outputs use the same final oracle. There is no oracle symbol in the graph vocabulary.

## One positive address per raw length

Use [the padded answers](summaries.md) on words beginning with one. At each $h\ge0$ choose **exactly one** positive raw word of the form
```math
0\,1^h0\,b_h\,x_h\,y_h,\qquad
b_h\in\{0,1\},\quad |x_h|=h,\quad |y_h|=2^h .
```
All other words beginning with zero give zero. Such words have strictly increasing lengths $`\ell(h)=2^h+2h+3`$. Define $`L=\{x_h:b_h=1\}`$.

On input $x$ of length $h$ guess $y$ of exactly $`2^h`$ bits, write the raw word with flag one and the supplied $x$, and accept on a yes. On $`1^h`$ guess both $x$ and $y$ in this test for $U$. A binary counter and scans suffice even allowing $`O(h+1)`$ steps per symbol. These tests are unambiguous. The complementary tests can guess the entire payload, require a yes, and check that the flag or word disagrees with the condition. Thus both languages and their complements even have unambiguous linear-exponent tests.

For a fixed flag and word there are $`2^{2^h}`$ possible last fields. These make it possible to hide the positive address against all the trials below, including trials that already know the flag or word from another source.

## Two kinds of stage

Effectively repeat each of the following tasks infinitely often, including every positive integer exponent constant $D$.

* For $j=1$, challenge a deterministic decision program for $U$.
* For $j=2$, challenge a deterministic output program for the first word. Include every positive integer $q$, allowing advice lengths through $`h-\lceil h/q\rceil`$.

Choose a fresh interval $`n\le h\le 2n`$ and a common clock
```math
R=D(2n+1)^j,\qquad p=2^R .
```
Use $`n\ge 2`$ so large that $`\ell(n-1)`$ exceeds the previous cutoff and $`\ell(2n)\le p`$. For large $n$ the latter even holds at $D=1,j=1$. A stage fixes all oracle bits of lengths through $p$. New raw lengths outside the interval get the default payload consisting of flag one and all-zero fields. In particular length $n-1$ realizes a leading-zero word.

For $j=1$ the target is a vector of $n+1$ arbitrary flags. Use the all-zero word at each of these lengths. For $j=2$ set all flags to one and vary one $h$-bit word at each length. In either case there are $`2^S`$ target vectors. The parameters $S$ and an upper bound $B$ on the logarithm of the number of advice lists are
```math
\begin{aligned}
j=1:\quad &S=n+1,\qquad B=0,\\[0pt]
j=2:\quad &S=\sum_{h=n}^{2n}h,\qquad B=\sum_{h=n}^{2n}(h+1-\lceil h/q\rceil).
\end{aligned}
```
The extra bit per length pays for variable advice lengths. For $`n\ge2q`$ in the second case,
```math
S-B\ge S/q-(n+1)\ge n(n+1)/(2q).
```

Let $H(R)$ count all potential summary bits through $p$ as in [the count](summaries.md#counting-all-the-shorter-bits-together). Require two more strict inequalities
```math
H(R)+B\lt S,\qquad
H(R)+B+R+\lceil\log_2(n+1)\rceil\lt 2^n . \qquad (3)
```
They are decidable. For arbitrarily large $M$ the ratio $`H(M)/M`$ is arbitrarily small. Take the largest $n$ with $`D(2n+1)^j\le M`$. Then $`M\lt D(2n+3)^j\le 25D n^j`$ for $`n\ge1`$, and $`H(R)\le H(M)`$. This yields the first inequality for arbitrarily large $n$ at each fixed task. The second then follows eventually because $S+R$ grows at most quadratically in $n$. Therefore a direct search for a suitable $n$ always terminates. No estimate on the convergence rate is needed.

## Defeat the actual assignment among all trials

Keep the old frozen prefix. Give every new raw word in the selected interval the temporary answer zero. Use the stated defaults outside it. For each assignment of all fresh summary bits through $p$ and each permitted list of advice strings, simulate the program on **all** $n+1$ unary inputs under this one assignment, for at most $p$ transitions per input. No such run can submit a word longer than $p$. Count timeouts and malformed outputs as failures. Inconsistent assignments are allowed in the trials.

* At most $`2^{H(R)+B}`$ output vectors occur. By (3), choose a target vector which is missing.
* At most $`2^{H(R)+B}(n+1)p\lt 2^{2^n}`$ probes occur over **all** trials. For each chosen flag and word select a last field whose raw address was never probed. This is possible even at the shortest length $n$.

Make exactly these selected addresses positive in the interval. Compute the actual fresh summary bits in order of length, with the now permanent raw strings. All computations are finite by the strict decrease of lengths in [the storage rule](summaries.md#two-unary-simulations). Freeze the entire prefix through $p$.

The actual assignment was tried, together with every advice list. For this assignment, every direct answer seen in each trial agrees with the final oracle. Indeed the only new raw positives relative to the trial are addresses it missed. Induction on transitions preserves the entire computation through the cap. The summary computations themselves may have inspected precisely these positives and may amplify their effect arbitrarily. Their **resulting bits** were already fixed in the matching trial. Hence for every permitted list at least one run disagrees with the target, times out or gives an invalid result.

All choices can use first witnesses in finite orders. To decide membership, run these effective stages until the word's length is frozen. The cutoffs strictly increase. Recursiveness requires no resource bound on this construction.

## Reading the lower bounds

For any alleged linear-exponent unary decision algorithm choose $D$ covering its eventual bound, including constant factors. The repeated $j=1$ stages refute it on arbitrarily large inputs. This applies to the two constant answers, so there are infinitely many occupied and infinitely many empty lengths.

For a quadratic-exponent output algorithm choose $D$ similarly and $q$ with $`1/q\le\epsilon`$. Its advice lengths eventually fit. Every repeated stage for these parameters gives a failure at an occupied length. This also defeats computation of $x_h$ for the **total** language obtained by ignoring the flag. Without advice, the final-interval language
```math
\{z:\exists x\in L,\ |x|=|z|,\ x\le_{\mathrm{lex}} z\}
```
is in $`\mathrm{NE}^A`$ and has no deterministic quadratic-exponent decision algorithm. Otherwise ask about the all-ones endpoint and binary-search the interval with at most $h$ additional queries to that algorithm. The reconstruction and all oracle work still fit the quadratic exponent.

This separates two machine assertions under simultaneous relativization. It concerns neither arbitrary preprocessing of a graph nor a change to the ordinary two-variable syntax. In particular an oracle verifier is not being encoded in that syntax. No unrelativized separation follows.
