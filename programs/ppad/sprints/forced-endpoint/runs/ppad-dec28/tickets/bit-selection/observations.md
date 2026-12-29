# Adaptive Boolean questions and the cost of selecting an endpoint

**Theorem for a restricted decoder.** There are explicit red instances at locality $K=2$ with $m=2r+2$ vertex bits, for every $`r\ge1`$, on which even arbitrarily many adaptive Boolean questions about an endpoint leave the following exact costs. A decoder can test $v$ individual vertices for membership in the answer set and return a list of up to $`\ell\ge1`$ vertices, of which at least one must be an answer. It may also receive $b$ bits about the instance. Write $`C_j`$ for the minimum number of products of two-element sets covering $`\{0,1,2\}^j`$, with $`C_0=1`$.

| Access besides the Boolean questions and membership tests | Necessary and sufficient for worst-case exact success |
|---|---|
| $b$ arbitrary Boolean functions of the description | $`2^b(v+\ell)\ge C_r`$ |
| $b$ individual bit probes to the specified printed layout | $`v+\ell\ge C_{\max(0,r-b)}`$ |

Taking $b=0$ and $`\ell=1`$ leaves at least $`(3/2)^r-1`$ membership tests. But reading one suitable table bit per block suffices with no tests. These query bounds allow free computation. The entire description remains available in the sprint’s unrestricted time model.

## Which queries are free?

Fix the family and its layout publicly. The instance index $z$ is hidden. In a finite deterministic tree the decoder may interleave the following operations in any order.

* Choose any Boolean function $f$ of a **vertex label**. Receive any member of $`f(E_z)`$, where $`E_z`$ is the answer set on input $z$. This includes the forced answer on agreement and either bit on disagreement. The function may depend on the transcript. It has no private access to $z$. Functions and local computation cost nothing here and the number of these calls has no fixed bound. Each observation can use a different underlying endpoint. The lower bound even allows the decoder to rely on a fixed answer to every repetition of the same function.
* Ask whether a single chosen vertex belongs to $`E_z`$. Charge one of the $v$ checks. On success that vertex may be returned immediately.
* Read a side bit in the specified model. Charge one of the $b$ bits. The arbitrary-function model permits an unrestricted function of the whole description at each node, even one that would be expensive to compute.

Budgets hold on every branch, which can be enforced by truncating impossible transcripts. Correctness is required on every input and for every legal deterministic reply rule. The lower bounds therefore apply also when repetitions may vary. The upper bounds ignore replies. Tree size, advice for the length and computation within each node are uncharged. The case where each function has only a fixed number of arguments admits an explicit [printed implementation](#realizing-the-questions-as-printed-instances).

**Common replies.** A family of nonempty answer sets has one deterministic rule $`R(f)\in f(E_z)`$ simultaneously for all $z,f$ if and only if its sets intersect pairwise. Disjoint sets are separated by the indicator of one. Conversely the images of a pairwise intersecting family intersect pairwise. Nonempty subsets of a two-element alphabet with this property share a point. Choose zero if common and one otherwise. This choice is made once for every function, so adaptivity and repetition do not help against it.

More generally, with **all** Boolean functions available and no side bits, the optimum $`v+\ell`$ for any finite family is the maximum, over pairwise intersecting subfamilies, of the minimum size of a set hitting every member. Indeed a common rule hides the subfamily. The candidates tested on the branch of negative checks, together with the final list, must hit it. Conversely, asking every Boolean function leaves only pairwise intersecting candidate sets by the indicator test. A minimum hitting set supplies the checks and list. This last direction is an unrestricted finite comparison with no efficiency claim.

## A two-local realization

Use digits $`D=\{0,1,2\}`$, written `00`, `01`, `10`, with `11` unused. For $`z\in D^r`$ set

```math
T_z=\{x\in D^r:\ x_j\ne z_j\ \text{for every }j\}.
```

Encode a vertex by two tag bits $c,t$ and $r$ two-bit blocks $x$. Write $`A_x=(1,0,x)`$, $`B_x=(1,1,x)`$ and $`s=(0,0,0^{2r})`$. Define $`a_j=1`$ when $`z_j=0`$ and $`a_j=0`$ otherwise, so $`a\in T_z`$. On block bits $h,k$ use the following maps, independently, for the coordinates of $g$.

| Omitted digit | Block map | Fixed digits |
|---|---|---|
| $0$ | $`(h,1-h)`$ | $1,2$ |
| $1$ | $`(h,0)`$ | $0,2$ |
| $2$ | $`(0,k)`$ | $0,1$ |

The maps on all bit strings, including unused codes, are

```math
S(c,t,x)=(1,c,\ \text{if } c \text{ then }x\text{ else }a),\space
\qquad P(c,t,x)=(c\land t,0,\ \text{if }t\text{ then }g(x)\text{ else }0^{2r}).
```

Each block output reads just a tag and at most one data bit. In particular the predecessor payload uses $t$ alone as its switch, even on blue words. Use fixed-width records with fixed offsets and one local choice of names and truth rows per block, including constant functions. Every printed bit depends on at most one $`z_j`$. Each successor low-bit table has a fixed row at $c=0$ giving the low bit of $`a_j`$. There are $`N=\Theta(r\log(r+1))`$ bits including names. These descriptions can be printed uniformly in polynomial time.

Only $s$ has a mutual edge from blue, namely $`s\to A_a`$, and $P(s)=s$. The only remaining mutual edges are $`A_x\to B_x`$ where $g(x)=x$, exactly $`x\in T_z`$. Indeed every red successor is of type $B$, and the predecessor of a $B$ is always of type $A$. Unused codes cannot pass the block fixed-point test. Thus $`A_a`$ is internal and

```math
E_z=\{B_x:x\in T_z\}\ \cup\ \{A_x:x\in T_z,\ x\ne a\}.
```

These $`2^{r+1}-1`$ answers are all red. For any two omissions there is a third digit avoiding both in each block. The resulting $B$ vertex belongs to both answer sets. No single answer works everywhere.

**Where consistency changes the result.** Suppose a call could instead request two bits of one endpoint with a guaranteed joint witness, even on a mixed input. Asking for the two bits of each digit then gives an allowed digit for each block. The witnesses may differ between blocks. Their assembled word $x$ lies in $`T_z`$, so $`B_x`$ works with $r$ such calls and no other access. With two separate Boolean calls even the digit $0$ could be returned by combining the high bit of $1$ and the low bit of $2$ when $0$ was omitted. This test separates consistency *within* a reply from consistency across the entire transcript.

## Covering argument and exact costs

A candidate $`B_x`$ hits precisely the indices in $`T_x`$, a binary subcube of the ternary index set. An $`A_x`$ hits at most the same indices. Invalid digits hit none. Conversely every binary subcube is $`T_x`$ for a unique omitted word $x$. Therefore the minimum number of candidates hitting the whole family is exactly $`C_r`$.

**Arbitrary side bits.** Fix the common reply rule. Follow both children of each side-bit question and only the negative child of each membership test, retaining the tested vertex. At most $`2^b`$ paths remain, with at most $`v+\ell`$ candidates on each including the final list. Every index must be hit, either at the first test that would have returned yes, or on the final list reached after all negative checks. This proves the first inequality, including for adaptive side bits. Conversely partition the centres of a minimum cover into at most $`2^b`$ groups of size at most $`v+\ell`$. The $b$ unrestricted bits can specify a group containing a hit, with ties fixed in advance. Test up to $v$ members and retain the remaining list if necessary. This upper bound charges only the information provided. Computing these bits from a printout is a separate cost.

**Individual printed bits.** Again use common replies and negative checks. Answer printed-bit probes according to an arbitrary fixed reference index. At most $b$ blocks have been touched. Fix those omissions to their reference values. Every setting of the untouched omissions has exactly the same printed answers along that path. If it has a positive membership test, the tested vertex hits it. Otherwise the final list must. Project these $`v+\ell`$ candidates onto the untouched blocks. Each covers at most one binary box there, in the sense that its hits lie inside that box. With $u$ untouched blocks, $`v+\ell\ge C_u\ge C_{\max(0,r-b)}`$ by projection. Conversely read the specified successor row in $`\min(b,r)`$ distinct blocks. The bits specify an allowed digit in each. Append the centres of a minimum cover on the untouched blocks and use type $B$. These candidates suffice as before. The arbitrary-bit bound and this probe bound also apply if the observations are omitted completely, since the matching upper bounds require none.

Volume gives $`C_j\ge(3/2)^j`$ without a literature premise. The [known upper estimate](evidence.md#covering-cost) is within a factor of two. In particular a polynomial number of checks and list entries still requires $`r-O(\log r)`$ individual printed probes. This is entirely affordable from the full input. The unrestricted decoder can even obtain $`B_a=S(S(s))`$ on this family. The common bit is constant. No cost bound here transfers to unrestricted separators.

## Realizing the questions as printed instances

The distinction between a free observation and a public instance matters. Fix an arity bound $`h\ge1`$ and a function $f$ given by a table on at most $h$ vertex coordinates. Normalize $`F(u)=f(u)\oplus f(s)`$. For a label $u$ add a leading colour $d$ and a trailing register $y$ of $p$ bits. Let $w$ be a fixed-width encoding of the requested coordinates and table, padded to $`p=O_h(\log(m+1))`$ bits. Print

```math
\begin{aligned} S'(d,u,y)&=(F(S(u)), S(u), w\land y),\\[0pt]
 P'(d,u,y)&=(F(P(u)), P(u), 0^p).\end{aligned}
```

The marker conjunction is bitwise. Every mutual edge has zero tail register at both ends, since $P'$ outputs zero and $S'$ preserves zero. On every incident label the leading bit equals $F$ of the old label. Conversely every old mutual edge lifts uniquely. Zero is still the source. Thus after undoing the known XOR, allowed replies are exactly $`f(E_z)`$, including full freedom for a mixed query. Locality is at most $2h$ on this family, length $`O_h(N)`$ and uniform construction time at most $`O_h(N^2)`$ by tabulation and scans.

The marker ensures one deterministic **printed** completion can realize a common reply strategy. Use a canonical layout with $p$ nondecreasing in $m$, so total width identifies $m$. Reading the marker rows recovers $f$. The template is recognizable by recovering each omission from its distinct block map, reprinting and comparing. Thus no identical query string needs incompatible answers. On this template choose a reply common to the images of the $B$ vertices alone, then normalize it. Those images are pairwise intersecting. Only the at most $h$ touched blocks matter, so enumerating their at most $`3^h`$ omissions and $`2^h`$ allowed fillings per omission suffices. This defines one polynomial-time rule on the template. Any hypothetical polynomial-time separator can be patched on this recognizable range at all lengths. For that patched rule all these observations together convey no information about $z$.

The restricted bound allows the queries to be formed privately and returns only the bit. Seeing the generated tables, choosing functions using uncharged input information, or changing which endpoints are present goes beyond this model. In particular any method implementing the [prefix condition](selection.md#three-answers-and-a-failed-prefix) with polynomial checks and $`o(r)`$ input probes must supply something beyond these observations.
