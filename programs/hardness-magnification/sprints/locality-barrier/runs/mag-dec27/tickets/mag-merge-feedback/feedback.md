# Identifying a block before the final decision

MERGE · Candidate hand proof · [Charged model](answer.md) · [Storage bounds (2)–(4)](profiles.md) · [Lean check](Saturate.lean).

The observation is the full exchange **up to the outside party's private decision**. In particular all responses to earlier messages, including any stopping choices, are recorded. On a nonempty transcript rectangle $`R\times C`$, for every two local inputs $`a,b\in R`$,
```math
1_Y(a,z)=1_Y(b,z)\qquad\text{for each }z\in C . \qquad (6)
```
Indeed with the same transcript and the same outside input, the outside party has the same information. The answer can vary with $z$. All positive results here use just (6) and the existence of a cylinder in $C$. They also apply to other interfaces satisfying these two conditions. Equality of an intermediate message without (6) would not suffice.

Use paid binary AND and OR, unary NOT and constants. Let $`N=2^n`$, $`s=n^2`$, $Y$ the exact yes set, $`K=\log|Y|`$, $`\ell=\log s`$, $`L=s\ell`$ and $`\Delta=s\log\ell`$, with binary logs. A block fixes a prefix $p$ of length $h$ and leaves $`d=n-h`$ suffix variables, giving $`B=2^d`$ local and $`m=N-B`$ outside positions. Assume $`h=\lfloor n/2\rfloor`$ or $`B=\Theta(n^4\log n)`$. Put $`t=\lfloor n\log n/8\rfloor`$, $`A_j=\sum_{i=0}^j\binom Bi`$, $`A=A_t`$. All claims hold for sufficiently large $n$.

## Guarantees and limits

* **Arbitrary prescriptions.** If $C$ contains all words satisfying at most $`h-3`$ outside bit prescriptions, every row of weight at most $t$ in $R$ is unique there even among nonsparse rows. This works at **every** prefix weight.
* **A test on locations.** Suppose erasing some three prefix coordinates maps the prescribed addresses to distinct addresses outside the projected block. For every $`2\le r\le A`$, the first possible collision of $r$ sparse rows under this condition occurs at
```math
q=L-\log(A-r+1)+O(\Delta) . \qquad (7)
```
Here $q$ counts the prescribed bits. Below the lower bound, any such cylinder in any one outside cell suffices to preclude the collision on that trace. At the upper bound there is an exact protocol with such a cylinder in **every** outside cell and a common trace on $r$ rows. For $`r=2`$ one can replace $`\log(A-1)`$ by $`\log A`$ within the error. The lower bound with $`\log A`$ gives uniqueness even against nonsparse alternatives.
* **At zero.** If the empty row and any different row share a trace with outside zero, a cylinder **through zero** inside that outside cell needs at least $`(1/32-o(1))N`$ pins. A cylinder elsewhere in the very same cell can have only $`O(L)`$ pins.

At the first collision in (7) the leading terms are $`31L/32`$ at half depth and $L$ in the smaller block regime by [the estimate for the local ball](profiles.md). For uniformly chosen distinct outside positions, even a fixed triple works with probability at least
```math
1-\frac{7q}{2^h-1}-\frac{7\binom q2}{m-1}.
```
There are seven other prefixes projecting onto the block prefix, and each address has at most seven other addresses with the same projection. The probability tends to one at $`q=O(L)`$. This concerns locations only. All labelings remain allowed. The conclusion is deterministic whenever the location test succeeds.

**Open range.** For adversarial locations the unconditional guarantee $`h-3`$ and the collision at the upper end of (7) leave a gap. Putting a one at the same suffix at all $h$ Hamming neighbors of $p$ already precludes erasing even one prefix bit when the chosen row is zero. This only obstructs a proof by erasure. The prescription by itself has a positive completion. The separate [unit-prefix obstruction](guard.md#unit-prefixes-can-require-incompatible-assignments) concerns simultaneous permutations.

## An exact size witness with one unused input

Here is the main device. Write three chosen prefix inputs as $`y,u,v`$ and all other inputs as $x$. Suppose there are functions $`D(x),W(x)`$ such that

1. the initial function equal to $y$ when $`W(x)=1`$ and $`D(x)`$ elsewhere costs at most $s$,
2. every point of the target block and every prescribed outside point has $`W(x)=0`$, with $D$ giving the target row $a$ and the prescribed values there,
3. the number of different $x$ with $`W(x)=1`$ exceeds $`L+O(s)`$, using the upper bound for the log number of circuits of size at most $s$ from [the consumer-pin count](answer.md#reaching-exactly-the-threshold).

Then there is a witness of **minimum size exactly** $s$ with the same specified values, independent of $v$. For each of the following changes substitute the indicated expression at the input port of a minimum circuit for the current function. All uses share one new gate. The old input is still available as a raw input. The cost increases by at most one per change. The functions always retain $D$ off $W$ and ignore $v$.

On $W$ start with $y$. Suppose the current value there is $`y\lor F(x)`$, independent of $u$. To add a conjunction of literals in $x$ to the disjunction, make the substitutions in this order.

1. Replace $y$ by $`y\lor u`$.
2. For a positive literal $`x_i`$ replace $u$ by $`u\land x_i`$. For a negative literal make three successive substitutions $`u\gets\neg u`$, $`u\gets u\lor x_i`$, $`u\gets\neg u`$. Their composition replaces the old $u$ by $`\neg(\neg u\lor x_i)=u\land\neg x_i`$.
3. Replace $u$ by the constant one. The conjunction is complete and $u$ can be used again.

Thus the endpoints include $`y\lor F(x)`$ on $W$ for every Boolean $F$, by taking a disjunction of point tests. They are distinct on setting $`y=0`$ whenever the labels on $W$ differ. By counting, some endpoint costs more than $s$. The first crossing on its sequence has a predecessor of cost exactly $s$. This is an existence proof with no algorithm for finding minimum circuits.

Let $f$ be that predecessor. Since $s$ is large, $f$ is nonconstant. Restricting away its unused variable $v$ preserves its minimum size by constant propagation and the reverse free extension. Take the outside part $z$ of its table. If $`b\ne a`$, the table $`(b,z)`$ depends on $v$. At a changed position flip $v$ to see the unchanged value in the other half. Fixing $v$ opposite to its value in $p$ leaves precisely the original function on the remaining variables. It also eliminates at least one reader of $v$ from any circuit for $`(b,z)`$, since the restricted output is nonconstant. Hence this table costs more than $s$. The pair of different decisions at the same $`z\in C`$ contradicts (6).

## Choosing the initial function

For a cylinder with at most $`h-3`$ prescribed positions, list their distinct prefixes along with $p$. Starting with no coordinates, keep a coordinate separating two currently tied prefixes until no ties remain. At most one fewer than the number of prefixes suffices. Three coordinates remain available to erase, so this proves the location test. Distinct suffixes at the same prefix stay distinct.

For the general location test, keep the $`h-3`$ remaining prefix coordinates and all suffixes. Apply [the arbitrary prescription estimate (3)](profiles.md#the-paid-extension-estimate) on these $`n-3`$ variables. For any $`0\le j\le t`$, any chosen row $a$ of weight at most $j$ and any $q$ prescribed values, we have a function $D$ as needed if
```math
\log A_j+q\le L-c\Delta \qquad (8)
```
for a sufficiently large absolute $c$. To see the slack directly, use the same suffix storage, partial interpolation and prefix selection as there with three fewer inputs. The bound is $`(jd+q)/\lfloor\ell-6\log\ell\rfloor+O(s/\ell)`$. The estimates only use $`d\le n`$ and $`j\le t`$. A prefix equality and a selection gate network for $W$ add $`O(n)`$ gates. Choose any surviving prefix different from the target and all projected prescribed prefixes. This is possible since $`2^{h-3}\gg q+1`$. Its equality test defines $W$ and leaves $`B\gg L`$ different suffixes free. This verifies all three requirements.

The same construction permits repeated projections if their values agree. A pin projecting to the target block is also harmless **for a particular row** if it prescribes that row's value. Discard such redundant requirements before applying (8).

Use $`j=t`$ for uniqueness. In particular (8) then includes all $`q\le h-3`$ because $`\log A\le(1/32+o(1))L`$. For (7) choose $j$ least with $`A_j\ge A-r+1`$. Since each increase multiplies the count by at most $`B+1`$, $`\log A_j\le\log(A-r+1)+d+1`$. Every set of $r$ sparse rows meets this smaller ball. That member must be alone by (8) in the claimed range. This proves the lower bound.

## One reply at the upper threshold

For the upper bound fix any $q$ addresses passing the location test with
```math
q=\lfloor K-\log(A-r+1)\rfloor+1 .
```
The [strict counting argument](profiles.md#counting-in-both-directions) supplies a labeling $J$ of those positions incompatible with at least $r$ sparse rows. Use $J$ also for the associated outside cylinder. Let $U$ be a set of $r$ such rows and $`a_*\in U`$. At every outside word in $J$ the answer on $U$ is no. At outside zero it is yes for all of $U$ by the sparse ball bound. The two cases are disjoint.

The outside party sends just the bit
```math
F(z)=[z\in J\ \text{or}\ z=0] .
```
When $`F=1`$ the block party replaces every row in $U$ by $`a_*`$. In every other case it keeps the row. It sends the resulting row. Equivalently it can send the row's projection index in $Y$ with a reserved failure code. The outside party decides privately on the recoded row and the original outside input. This is exact on all inputs. At $`F=1`$ a single trace on $U$ includes both accepting and rejecting pairs. Every nonempty outside cell is either $`J\cup\{0\}`$ or its complement. The complement contains a cylinder on the same positions by taking a nonzero labeling different from the one for $J$, possible since $q$ grows. This proves (7). At $`r=A`$ a completely unextendible assignment suffices. At $`r=2`$ one only needs to exclude two rows.

The distinction from a **recorded answer** is essential. Including that answer splits the mixed trace above and leaves a singleton outside on its accepting part. The original global condition in that model forces $`q=m`$ exactly by [the saturated row argument](answer.md). Individual monochromatic traces instead obey [the separate accepting and rejecting thresholds](profiles.md). Neither condition is assumed for (6).

## Any cylinder through zero

Take $`a=0`$ and require zero on a set of $q$ outside positions. These are the only prescriptions a cylinder through zero can have. Choose three prefix coordinates $`y,u,v`$ and one suffix coordinate $b$. Group the table into sets of 16 points by fixing the other $`n-4`$ coordinates. Mark a group bad if any of its points is in the block or among the prescribed zeros. At most $`B+q`$ groups are bad.

On $`n-4`$ variables there is a fixed set of $`M=L-O(\Delta)`$ positions supporting **every** labeling with zero elsewhere at cost at most $`(n-4)^2`$. This follows from [the stored subcube in (3)](profiles.md#free-outside-coordinates-with-all-other-outside-labels-zero) at zero row weight, applied with input length $`n-4`$ and its own half-depth split. The change in $L$ is $`O(n\log n)`$. Translate this set by bit flips. Under a uniform translation each position is uniform among the groups. Some translation has at most
```math
b_{\rm bad}\le 16 M(B+q)/N
```
bad positions. Store the indicator of the good positions of that translated set, zero anywhere else. Evaluating the translation costs at most $`n-4`$ NOT gates on top of storage. Use this indicator as $W$, independent also of $b$, and start with $`W\land y`$. The total is at most $`(n-4)^2+(n-4)+1\le s`$. All required labels remain zero.

For $x$ in the construction above there are now $`2(M-b_{\rm bad})`$ free choices, including the two choices of $b$ per good group. Thus a collision is impossible whenever $`2M(1-16(B+q)/N)`$ exceeds the log circuit count $`L+O(s)`$. Solving this inequality gives the claimed necessary lower bound
```math
q\ \ge\ N\left(\frac{1}{32}-O\left(\frac{\log\ell}{\ell}\right)\right)-B . \qquad (9)
```
This estimate makes no typicality assumption. It uses the empty row and zero outside. It does not bound the minimum codimension of cylinders disjoint from zero in that cell.

## Verification scope

[Saturate.lean](Saturate.lean) checks that the allowed substitutions generate all stated disjunctions, preserve the entire off-guard background and reach exact cost assuming each substitution increases cost by at most one and a hard endpoint exists. It also verifies the integer implication for the number of good positions. The charge per substitution, circuit enumeration, stored supports, probability bounds and the elimination of an essential reader remain hand arguments. Run

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/Saturate.lean)
```

Run `python3 -B feedback.py` in this directory. [The controls](feedback.py) test 6,560 endpoints and 139,968 substitutions over 255 masks, 41,728 erasure tests, all 65,536 bad sets in a 16-group translation average, and 107,520 input pairs of 210 illustrative protocols. The 200 cases with at least two pins also check a cylinder on the same positions in every cell. The remaining ten cases only check pointwise agreement and the mixed trace.

With Lean 4.19.0, `realize` uses `propext` and `Quot.sound`, `unchanged` uses `propext`, and `exactSize` and `enough` use `propext`, `Classical.choice` and `Quot.sound`.
