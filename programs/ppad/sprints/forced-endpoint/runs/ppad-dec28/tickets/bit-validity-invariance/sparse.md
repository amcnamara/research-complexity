# Charging an exact sparse circuit inside a validity-invariant test

**Lower transfer for [uniform](../../../../../../OBLIGATIONS.md).** Consider the following tally languages. On $`1^d`$ guess a row $y$ of polynomial length. A fixed polynomial-time printer either rejects the row or gives a nonempty proper list $Z$ of distinct $a$-bit words and a nonnegative unary budget $k$. All sizes, including $a$, may depend on the row. The condition is

```math
1^d\in L\quad\Longleftrightarrow\quad\space
\exists y\ \big[\text{printer succeeds and }\mathrm{size}(\mathbf 1_Z)\le k\big].\qquad (1)
```

Here $`\mathrm{size}`$ counts arbitrary binary truth tables with free fanout, raw bits and two constants, and one output reference. The indicator is zero **everywhere** off the list. We may require that it depend on at least two variables, so negating the output or complementing inputs costs no gates. Cases of at most one essential variable can be recognized directly from the list by checking closure under individual bit flips and decided by the four unary tables. Replace a decided positive case by the two-bit singleton at budget one, and reject a negative case. Empty or full lists would be just as easy. Pad guessed rows by ignored bits to a common positive polynomial length for both sides.

**Theorem.** Every disjoint pair of languages of form (1) occurs as failure of two fixed tests up to one common increasing polynomial padding. Each test needs only the width, length and evaluations of the validity bit and the predicate. Both maps can change arbitrarily. All fitting predicates and all eligible graphs are admitted. Even with the row determined, the comparison in (1) is an exact circuit-size question. No efficient procedure for proving equivalence to a list is presumed.

In particular **every disjoint tally $`\mathrm{NP}`$ pair** occurs. Use the successful rows of an ordinary verifier and the two-bit singleton above. On the other side, (1) is in tally $`\Sigma_2^{\mathrm P}`$ by guessing a row and circuit and checking on every word. We do not identify those two bounds.

## Model

Use the [parent's exact layout](https://github.com/amcnamara/research-complexity/blob/d06b40ad8b69ee981e5b0302ba524911c0bc6200/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-graph-invariance/length.md#charging-the-full-print) with a genuine shared verification result in the prefix. Its value must agree with the ordinary relation on every raw name,

```math
P(0)=0\ne S(0),\qquad R(w)=[P(S(w))\ne w]\lor[w\ne0\land S(P(w))\ne w].
```

An eligible print at length $M$ has at most $`D=(M+2)^3`$ invalid names. A prediction misses when no valid name attains the predicted bit. On mixed inputs both bits are available. Invariance requires the same reply whenever $M$, raw width $n$ and the two full functions $R,C$ are the same. A single program per test must work on **all** those prints and at every length. The menu promise requires some common successful coordinate per length.

With $g$ prefix and $s$ additional gates, the bit charge is

```math
H(v)=2\lfloor\log_2(v+1)\rfloor+3,\qquad\space
W=\lceil\log_2(n+2+g+s)\rceil,\qquad\space
N(n,g,s)=H(n)+H(g)+H(s)+(g+s)(4+2W)+(2n+2)W .
```

Use the unary binary-length header and actual binary digits of $v+1$ as in the parent. There are four truth bits and two earlier-wire references per gate, $2n$ map references and one verification reference before the suffix, then the predicate reference. Dead gates are permitted. Tests will charge even the construction of their requested words. The truth requirement on the verification wire is used in the lower bound. A model in which the field may contain an arbitrary value would require a different cost calculation.

## Realizing a validity function at no additional gate cost

Suppose invalid names are confined to a face $`(u,v)=(1,0)`$ in two raw positions. From any prefix computing the required $R$ use only references for the two maps. They preserve the other coordinates and set

```math
S(w)_{u,v}=(1,R(w)),\qquad P(w)_{u,v}=(u,0).
```

At zero the source condition holds. The forward composition sets the pair to $`(1,0)`$, so every off-face name passes. On the face, all names are nonzero and $P$ fixes them. The reverse composition disagrees exactly when $R=1$. This proves the claimed relation. It allows a forward failure at zero. Every wire used for verification is charged exactly once.

For comparison, for any $R$ with $R(0)=1$, even without the face, use $P$ equal to the identity and let $S$ XOR one raw bit with $R$. This costs one additional binary gate. The [one-slot rewrite](https://github.com/amcnamara/research-complexity/blob/d06b40ad8b69ee981e5b0302ba524911c0bc6200/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-graph-invariance/comparison.md#stress-test-with-a-stronger-identification-of-graphs) shows why spending a gate without accounting for it can matter.

## Restricting the inputs of an unknown circuit

Suppose a circuit has $m$ gates and depends essentially on $b$ specified bits. Fix those bits arbitrarily, and possibly other bits too, leaving a function with at least two essential variables. The restricted function has a circuit with at most $m-b$ gates.

Trim to the output cone. Propagate **syntactic** fixed status from the fixed bits and the two constants through gates whose two operands are fixed. Let $h$ be the number of these gates and $j$ the number with just one fixed operand. The root is not fixed. Every one of the $b$ input bits and every one of the $h$ gates feeds at least one of the $2h+j$ fixed-operand ports. Hence $`b+h\le 2h+j`$. Delete the $h$ gates and bypass the $j$ unary tables, propagating constants or changing downstream truth tables to absorb negations. Any final negation can be absorbed at the last surviving output gate since the restricted function still needs two variables. This deletes at least $b$ gates even with arbitrary sharing. It is unnecessary for the fixed bits to remain essential one by one after substitution.

## One length for both sides and every row

Choose an increasing integer polynomial $`p=p(d)\ge d+2`$ bounding the row length, $a$, $k$, and $`t=|Z|`$ for both printers. Let $W$ be the least even integer at least 32 with $`B=2^W\ge (64p)^6`$. Start with

```math
n_0=g_0=3B/8+d,\qquad s=B/16-1,\qquad h(d)=N(n_0,g_0,s)=M .
```

This $h$ is strictly increasing, polynomially bounded and computable in polynomial time on unary inputs, and $`h(d)\gt d`$. In the rest of the proof $W$ will indeed be the address width. Let

```math
D=(M+2)^3,\qquad r=\lceil\log_2(D+1)\rceil .
```

For a successful print of a row do Euclidean division, allowing negative quotient,

```math
k-a=j(W+1)+f,\qquad 0\le f\le W.
```

Take

```math
n=n_0-j(W+2)/2,\qquad g=g_0+jW/2,\qquad b=n-a-r .
```

Then $`g-n=k-a-f`$, or

```math
g=k+b+(r-f).\qquad (2)
```

Here are the bounds justifying the arithmetic. Both offsets in $n,g$ have absolute value at most $p+W+2$ by division. Thus $`n,g`$ are each within $`B/64`$ of $3B/8$, using $`2p+W+2\le B/64`$. Throughout, $`B/2\lt n+2+g+s\lt B`$. The headers for $n,g$ remain unchanged and $`H(g+s)=H(g)`$. The linear change $`(4+2W)jW/2-2Wj(W+2)/2`$ cancels. Hence $`N(n,g,s)=M`$ exactly. We have $`B\le M\le 8BW`$, $`3W\le r\le 5W`$, $b\ge2$, and $`s\ge(p+1)r+2`$. For example the latter follows from $`p\le B^{1/6}/64`$ and $`W\le B^{1/4}`$ for these widths.

**Prefix ceiling.** Any legal print of width $n$ at this same length has at most $g$ prefix gates, even if its split and tables change. Suppose $`g'\gt g`$. If $`g'+s'\gt g+s`$, the prefix header cannot shrink, the suffix header can save at most $H(s)-3$, and one more record costs at least $4+2W$ with all address widths nondecreasing. As $`H(s)-3\lt 4+2W`$, the new print would be longer. Otherwise $`g'\le g+s`$ leaves the prefix header unchanged and $`s'\lt s`$ strictly reduces the suffix header since $s+1$ is a power of two. All other terms are nonincreasing. The new print would be shorter. This proves the ceiling. In particular a reader knowing $M,n$ can use the ceiling without imposing a syntactic test on a particular implementation.

## Repetitions at the invalid-name bound

Translate the printed list by XOR with its first word so that it contains $`0^a`$. Keep the name $Z$ for the translate. Translation preserves the size comparison by changing input polarities in the truth tables. Take the largest odd integer $L$ at most $`D/(t\,2^f)`$ and put $`J=2^fL`$. Then

```math
tJ\le D\lt (t+1)J,\qquad p+1\le J\lt 2^r .\qquad (3)
```

Indeed $`D/t-2^{f+1}\lt J\le D/t`$ and $`D\ge B^3\gt 2^{f+1}t(t+1)`$. Also $`D/(t+1)\ge p+1`$. The width has ample room for the $f$ low bits.

Format raw names as $`(e,h,x)`$, with $r$ bits of binary copy number $e$, $b$ bits of padding $h$ and $a$ data bits $x$. Write $`h_*=(1,0,\ldots,0)`$. The intended invalid list is

```math
\{(e,h_*,x):0\le e\lt J,\ x\in Z\}.\qquad (4)
```

At the anchor $`x=0^a`$ the name for copy $e$ is simply its $r$ bits followed by a one and zeros up to width $n$. Thus the test can read those positions even **before** decoding a row. It does not need to know $a,b,t,f$ at that stage.

For the indicator of (4), use the data indicator, all $b$ padding literals and the comparison of the high $`r-f`$ bits of $e$ with $L$. A strict comparison with an odd positive constant less than $`2^{r-f}`$ is a read-once formula on those bits with one fewer binary gate. Start from the negated low bit. Moving toward more significant bits, use the negated bit AND the accumulated result when the corresponding constant bit is zero, and the negated bit OR that result when it is one. Absorb literal polarities into the tables. Conjoin the three pieces and negate the final output to obtain $R$. The charge beyond the data circuit is $`b+(r-f)`$ gates, exactly as in (2). Lift this $R$ to the maps by the first two padding bits, at no extra cost.

The fixed tests will require the following points of $R$ by direct evaluation.

* Require zero on all of (4).
* At the first anchor, flip each of the $b$ padding bits separately and require one.
* At the anchor of copy $J$ require one. For each high bit that is set in $L$, changing just that bit of the high part from one to zero gives an inside copy. For each high bit zero in $L$, start instead at high part $L-1$ with low part zero and change just that bit to one. Require one at this new outside copy. Subtracting one from odd $L$ changes only its low bit, which was set. Every one of these latter flips therefore increases the high part beyond $L$.

All $`b+(r-f)`$ specified bits are consequently essential to any passing validity function, regardless of its other values. These are polynomially many evaluations, including the entire mandated list of at most $D$ words.

Conversely suppose an eligible graph meets these tests. At least one of the $J$ copies has no other invalid $x$ at padding $`h_*`$, by (3). Otherwise there would be at least $`(t+1)J`$ invalid names. Fix that copy number and the padding. The genuine verification circuit becomes the complement of the translated data indicator. Its prefix has at most $g$ gates. By the restriction argument and (2), at most $k$ gates suffice after fixing, proving the original size test. This implication is existential. The program neither searches for a clean copy nor claims to certify an unknown circuit against a list.

## The two tests

On length $M$ find the unique $d$ with $`h(d)=M`$ if any by scanning $`0\le d\lt M`$. At other lengths use a common fallback. For side $i$, read the predicate at anchor copies $`1,\ldots,|y|`$ to get the bits of the padded row, using its known length. Require anchor zero to have predicate one. Reject the special branch if the width is too small for those addresses. Apply the side's printer to this row. Require success and the **computed** width $n$ to equal the observed name width. Require the validity evaluations above, $R(0)=1$ and $C(0)=0$. If all checks pass predict one. Otherwise predict the predicate's value at the first valid name in binary order.

Only parse well formed inputs, with range checks before allocation. The fallback uses at most $D+1$ evaluations of the actual relation or the whole cube if shorter. Use a default bit outside the domain on failure to parse or find a name. Validity of an individual name can always be checked by composing the supplied maps. The legal ordinary relation is total, so the fallback is correct. Matrix printing, widths, the entire mandated list, the point checks, predicate and map evaluations, and any scans use one fixed deterministic polynomial time bound in $M+2$ for the two given printers. Invariance follows directly from the observations. Constants are handled correctly. If complement symmetry is wanted, read every predicate value relative to its value at zero by XOR, dropping the zero-value requirement on the original predicate and predicting the opposite of that value on success.

A miss can occur only on the special branch. Thus the preceding lower bound extracts an affirmative row of (1), even from an arbitrary implementation. If a row works, print the graph above, filling any unused prefix slots. In the suffix set $C$ equal to the conjunction of $`\neg R`$ and the test that $e$ is zero or belongs to the set of one positions of $y$ numbered from one. Comparing to at most $p+1$ explicit $r$-bit constants, taking the OR and gating with $`\neg R`$ fits in $`(p+1)r+2\le s`$ gates. Fill the rest. By (3) all required anchors are present. This yields the desired row, yet no valid name attains the predicted one.

For each side the precise failure language is therefore

```math
B_i=\{1^{h(d)}:1^d\in L_i\}.
```

The same $h$ serves both sides even for unrelated list sizes, budgets, data widths and row lengths. Disjointness is used only to guarantee a common good coordinate throughout each length. At no point is an answer transferred from a different length. The fact that a short circuit exists in (1) is enough to establish existence of a missed query. A verifier for that fact or an algorithm to choose an index has an additional obligation.
