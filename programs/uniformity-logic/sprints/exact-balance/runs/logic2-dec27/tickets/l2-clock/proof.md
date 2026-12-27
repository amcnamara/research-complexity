# A single universal test suffices

[Parent statement](statement.md) · [Verification and earlier results](audit.md) · [Arithmetic in Lean](Encoding.lean)

**The conditional claim holds.** Place the source machine description, word and time allowance inside the number that the blank machine guesses. Only one universal test needs a known running-time bound. The graph compiler runs once on the blank machine for that test. No description or time bound for a proposed inspector enters the construction.

## One binary language

Use the machine convention of the parent statement. For binary inputs, initially put the word starting at cell zero of tape one, with blanks everywhere else. For $`\mathrm{NE}`$ use deciders with a time bound on every branch. Use a single accepting halt. Several accepting stops can route to it with one extra transition, absorbed in the bound. Ordinary two-sided tapes, if used for the source class, can be simulated with two tracks for positive and negative positions, an origin flag and head side in the control. Setting origin flags and adjusting a stop convention costs at most a fixed factor and additive constant per fixed machine. This normalization precedes the choice of the source time bound. We do not change the clock of any machine sent to the compiler.

Write $`u(i)=1^i0`$ and $`f(w)=u(|w|)w`$. Use the following concrete binary format.

* In a machine description $e$, all numbers use $u$. The header gives state count $q$, tape count $k$, alphabet size $r$ and row count $s$. Require $`q,k\ge1`$, $`r\ge3`$ and $`s\ge0`$. Indices start at zero. State zero is initial and $q-1$ is the accepting halt. Symbols with indices zero, one and two are blank and the two input letters in order.
* Each of exactly $s$ rows gives a source, a target and $k$ triples of read symbol, written symbol and move index, in tape order. The three move indices mean left, stay and right. Require all indices in range and forbid rows leaving the accepting halt. Duplicate rows cause no problem. A nonaccepting dead end rejects. A head at zero cannot take a row moving it left.
* The test $U$ on $y$ parses $`f(e)f(x)1^a`$. Read each length to the first zero and then consume exactly that many bits. Require only ones in the remaining suffix. Reject every failed parse, invalid description and unconsumed bit of $e$. In particular the empty $y$ fails. The inner word $x$ may be empty or start with zeros. Allow $a=0$.

Accept if some path of the described machine accepts $x$ within $`H=2^a`$ transitions. Inspect the initial state before any move and inspect the state reached by the last allowed move. Never take move $H+1$. In particular $q=1$ permits an initial success with no moves and $a=0$ allows one move. The **inner** test uses this inclusive budget. Its answer will be stored until one **exact** outer time.

### Uniform simulation cost

Let $`b=|y|`$ and, for a valid parse, $`N=b+H+2`$. The universal simulator has a constant number of physical tapes. In particular it has no tape per input row or simulated tape. The following deliberately loose accounting gives an effective constant independent of the machine described by $y$.

| Work | Bound in one-sided tape transitions |
|---|---|
| Validate both frames and $e$ | All fields have length at most $b$. Unary lengths bound even the declared counts before validating the rows. At most $`O((b+2)^2)`$ field checks with repeated scans and unary comparisons of cost $`O((b+2)^2)`$ each suffice, also on invalid inputs. |
| Build the limit and the initial configuration | Double one tally $a$ times to form $H$. Represent each of at most $b$ tapes by $N$ slots with a head bit and a padded symbol field of width $b+1$. The allocation fits since no head passes position $H$ and $`\lvert x\rvert\le b`$. The entire layout takes $`O(N^3)`$ symbols. Even one full scan per symbol written costs $`O(N^6)`$ in total. |
| Take one simulated step | Guess one row by a single scan with a select or skip choice, rejecting failure to select. Check the state, every read and every left boundary before updating. Copy the layout to a fresh buffer with changed symbols and head marks, using that same row. A pass per tape locates its marked slot and the adjacent destination if needed. Even one entire layout scan per bit of the selected row and per tape, plus resets, a state check and a tally update, fits $`O(N^2)`$ scans of $`O(N^3)`$ symbols. Swap the two buffers by changing control state. |
| End the branch | At most $H$ steps, with the stopping checks above. Invalid choices reject. No branch searches through alternative histories. |

Scanning from the left and returning uses an origin marker on the work tapes. All loops are over specified fields, slots or marks. Their constant costs can be bounded by counting transitions in the fixed scan routines. Thus $`O(N^6)`$ suffices for every well-formed branch, and failed parsing has the separate polynomial bound above. In particular $`a\le b`$ gives $`U\in\mathrm{NE}`$.

For any binary $`L\in\mathrm{NE}`$, fix its normalized machine description $e$ and an integer $`K\ge1`$ covering its branch times by $`2^{K(m+1)}`$ for every input length $m$, including zero. Its reduction sends $x$ to the triple above with $`a=K(m+1)`$. The output length is

```math
b=2|e|+2m+K(m+1)+2.
```

Writing this takes linear time for the fixed source. Membership agrees in both directions by the branch time bound. No procedure extracting a time bound from an arbitrary description is needed.

## Exact outer times

Index **every** possible word $y$ by the positive integer $`j(y)`$ with canonical binary numeral $1y$. This is a bijection including $`j(\varepsilon)=1`$. The length bands $`2^b\le j(y)\lt 2^{b+1}`$ are disjoint, and within one band the suffix bits distinguish the words.

On a delimited unary input of $j$ marks, count in binary by repeated increment, reverse into standard order if needed, erase just the leading one and run the test above on the remaining word. Include data access, copying, initialization and storage of the result. Repeated scans cost $`O((j+2)^2)`$ for the conversion. For a valid parse $`H\le2^b\le j`$ and $`b\le j`$, hence $`N\le2(j+2)`$. The parser also fits for any invalid word. Fix positive integer constants $C,p$ from this implementation with cost at most $`C(j+2)^p`$ on every branch. For example take $p=6$ with $C$ increased to cover all routines and small sizes. Set $d=p+C$. Then

```math
C(j+2)^p \lt (j+2)^d
```

because $`C\lt 2^C\le(j+2)^C`$. Choose $d$ before constructing the timer. It depends only on this unary test, which runs unmodified on its own tapes in the product machine.

### Joint transition ledger

Use one data tape, $d$ timer tapes and the fixed extra work tapes of that test. The following count uses a joint instruction as one tick, including when all timers reverse together.

| Phase | Ticks | Action |
|---|---:|---|
| Begin | $1$ | Write left delimiters at zero on data and timers and move right. |
| Guess | $j$ | Write the same positive number of marks on all of them, moving right on each. Require the first mark. Thereafter choose between another mark and the next phase. |
| End the guess | $1$ | Write the right delimiters and move left. The choice itself is this write transition. |
| Return | $j$ | Move left on each mark. |
| Start | $1$ | Stay at the left delimiters and enter the test start state with all timers directed right. |
| Test and time | $`(j+2)^d`$ | Run one test step per tick until its answer is stored, then hold it. Enter a forced accepting or rejecting halt on the first final timer relay according to the stored bit. |

Each subsequent tick signals the first timer. A signalled timer moves one cell in its direction unless it is reading its destination delimiter. At that delimiter it stays, reverses and signals the next timer **in the same transition**. An unsignalled timer stays unchanged. Given the scanned tuple and directions, the relays are a finite function of the initial run of timers facing their destination delimiters. The finite joint table combines that function with each enabled instruction of the test. This requires no serial carry steps and never moves left from zero.

A timer starts at its departure delimiter. It takes $j+1$ signals to reach the other end, then one to relay and establish the reversed starting condition. After $s$ incoming signals it has sent $`\lfloor s/(j+2)\rfloor`$ relays. Composing the divisions gives $`\lfloor s/(j+2)^d\rfloor`$ final relays after $s$ ticks of the last phase. The strict margin guarantees that the bit is already stored at the first one. Internal success is never an accepting state of the blank machine.

Let $M$ be this **one** blank machine. Its initial state cannot accept. A never-ending guess has no stop. The final relay changes the state on that tick and the forced stop adds zero. Thus

```math
T(j)=2j+3+(j+2)^d,\qquad
A_M=\{T(j(y)):y\in U\}.
```

Indeed every accepting run makes one finite guess and stores a successful branch of $U$. Conversely any successful branch can be run after the corresponding guess and held through the relay. Several histories for one word can coincide in time. No two different words can do so, since $T$ increases strictly and $j$ is injective.

## Transfer to one graph size

Invoke precisely the [compiler premise](statement.md) for $M$. Write $`c=c_M`$ and $`\theta_*=\theta_M`$. The compiler may take any finite time to produce this fixed data. It is independent of $e$, $x$ and $K$. Define

```math
S(y)=2c\big(T(j(y))+1\big)^2.
```

Every $`y\in U`$ gives a balanced witness at $S(y)$. Conversely a witness at that size forces some accepting time by equality of the entire spectrum. The positive square map on nonnegative times is injective, so that time must be $`T(j(y))`$. The timer then forces the word $y$ itself. In particular an invalid triple never maps to a yes instance. Zero transitions would map to $2c$ under the premise, distinct from size zero. The constructed $M$ never accepts there. The argument needs no count of graphs, computations or encodings of the same witness.

### Numeral length

Put $`\ell(z)=1+\lfloor\log_2 z\rfloor`$ for positive $z$. Since $`j+2\le2^{b+2}`$ and $`d\ge1`$, we have

```math
T(j)+1=2(j+2)+(j+2)^d
  \le 3(j+2)^d \lt 2^{(b+2)d+2}.
```

It follows that

```math
\ell(S(y)) \le \ell(2c) + 2\big((b+2)d+2\big).
```

Prefix a one and perform ordinary binary integer arithmetic. There are a fixed number of additions and multiplications on $`O(b+1)`$ bits, including writing the canonical result. Schoolbook arithmetic takes polynomial time even with sequential scans. This computation never writes $j$ in unary. Substitution of the triple length shows a linear output bound in $m+1$ for each language. In particular the same $`\theta_*`$ works for all languages.

## Membership and the uniform direction

Consider the **joint binary** language with input $`f(z)\,\mathrm{bin}(n)`$, where $z$ is an explicit ordinary formula string of length $l$. Reject malformed encodings, non-sentences, disallowed symbols, sizes with leading zeros, zero and empty numerals. Syntax, scope and the two allowed names can be checked by parsing. The input uses $`2l+1+\ell(n)`$ bits for a positive canonical size.

Guess one adjacency table on $n$ vertices. Verify symmetry, diagonal zeros and the degree bound. For each vertex in turn, interpret $F$ as its singleton on **this unchanged table**. Evaluate the syntax tree from the leaves with a Boolean table for each subformula on both names. There are at most $`n^2`$ assignments per table, including redundant coordinates for unused names. A quantifier scans up to $n$ values for its bound coordinate. This also implements shadowing. Count the true sentence values and test exact equality after doubling.

There are $`O((l+1)(n+1)^4)`$ table operations over all choices of the marked point. Even sequential searches for entries cost polynomial time in $l+n+2$, since the tables, indices, parses and counts have polynomial length in that quantity. Every branch has such a bound with **one fixed exponent**. An accepting branch exists exactly for a graph satisfying the shared test. Thus the joint binary language is in $`\mathrm{NE}`$, as is the binary spectrum at any fixed sentence, including the one proved hard above.

If $`\mathrm E=\mathrm{NE}`$, run the resulting single deterministic binary decider after parsing the explicit pair and counting the unary input in binary. Including conversions and initial setup this takes

```math
2^{O(l+1)}(n+2)^{O(1)}.
```

This supplies the required uniform inspector. Fixing a sentence yields a polynomial unary decider for it. Even the weaker premise of unrelated polynomial unary deciders for all fixed sentences includes one for $`\theta_*`$.

## From just one unary decider back to class equality

Suppose that last decider exists. For each fixed source $L$, compute the triple and the binary numeral above, then **write all** $S(y)$ unary symbols. A decreasing binary counter with resets takes $`O(S(y)(\ell(S(y))+1))`$ time. Run the one decider to completion. Its time is bounded by $`A(S(y)+2)^h`$ for some constants $A,h$ for this fixed sentence. Neither constant is requested, computed or used as a timeout. The bit bound gives total deterministic time $`2^{O(m+1)}`$. Hence $`\mathrm{NE}\subseteq\mathrm E`$ and the one-branch simulation gives the reverse inclusion.

A merely polynomial bit bound such as $`(m+1)^2`$ would only guarantee time $`2^{O((m+1)^2)}`$ by this argument. Even with the linear bound, this reduction gives no decision on class equality. The reviewed language-by-language route still suffices for the all-sentences implication independently of the new audit of a universal test.
