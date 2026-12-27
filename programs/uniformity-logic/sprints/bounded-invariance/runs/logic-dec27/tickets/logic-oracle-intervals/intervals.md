# Unary decisions and the first word of a final interval

**Yes.** There is a recursive membership oracle $A$ with both of the following properties.

* Every unary $`\mathrm{NE}^A`$ language belongs to $`\mathrm E^A`$.
* Some binary $`L\in\mathrm{NE}^A`$ is a final lexicographic interval at each length, possibly empty. No deterministic machine with $A$ can decide membership in $L$, or on $`1^h`$ return the first word of $L$ at length $h$ or absence, in time $`2^{O((h+1)^2)}`$. In fact even the **last bit** of that word, with zero on absence or the empty word, is impossible in time $`2^{2^{o(\sqrt h)}}`$ in this model. The same stronger exclusion applies to both tasks.

The lower bound has many words per occupied length but just **one accepting path per accepted input**. All words have fixed width including leading zeros. No advice or random bits enter the statement. This is a candidate proof of relative language claims for the [oracle obligation](https://github.com/amcnamara/research-complexity/blob/49fcb59de98c6e56c8f17d8915f002ef51d44475/programs/uniformity-logic/OBLIGATIONS.md). They add no predicate to graph syntax.

The [upper bound](upper.md) gives the matching order of the inner exponent at every oracle with the unary collapse. It also gives the singleton and space controls. The [size criterion](census.md) determines exactly which computable bounds on the number of accepted words guarantee quadratic-exponent recovery across such oracles. See the [source comparison](prior.md).

## One charged interface

Use linear exponents $`2^{O(n+1)}`$ at input length $n$ for $`\mathrm E`$ and $`\mathrm{NE}`$, deterministic and nondeterministic respectively. The [earlier convention](https://github.com/amcnamara/research-complexity/blob/eaa4402520b36eeb742822d662dc4bb589f2e7fb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-prescribed/oracle.md#a-common-encoding) applies throughout. All machines see the same membership bit for each string. A fresh query tape is empty. Each symbol costs at least one step to write. Submission and reply cost a step and clear the tape. No input or old query supplies a query for free. Charge all setup, simulation, copying, input generation for subcalls and output writing. Absence is distinct from any word. With a clock of $p$ steps there are at most $p$ probes, each of length at most $p$, even if later probes depend arbitrarily on replies.

Use raw addresses

```math
  0\,1^h\,0\,x\,y,\qquad |x|=h,\quad |y|=2^h,\qquad
  \rho(h)=2^h+2h+2 .
```

Accept $x$ in $L$ if some such address belongs to $A$. Copy the header and $x$, then guess and write one bit at a time using a binary counter of $h+1$ bits. The full cost including the reply is $`O((h+1)2^h)`$. One string $y$ determines one branch. We will retain at most one positive address for each $x$.

## Which unary bits are available

Effectively enumerate pairs of a nondeterministic oracle program and a positive integer $`d_e`$, with indices $`e\ge 1`$, covering all pairs. Use

```math
 t_e(k)=2^{d_e(k+1)},\qquad
 a_e=2d_e+2^e,\qquad
 \lambda(e,k)=2^{a_e(k+1)} .
```

Use just one address for this pair and $`k\ge 0`$. Begin with $`1\,1^e\,0\,1^k\,0`$ and pad on the right by zeros to length $`\lambda(e,k)`$. The header fits and the two runs are delimited even at $k=0$. This bit is one iff some branch accepts $`1^k`$ within $`t_e(k)`$ steps. Set all addresses outside these and the raw format to zero.

Given raw choices through any finite length, compute all these summary bits through that length by increasing address length. Every source probe has length at most $`t_e(k)\le\sqrt{\lambda(e,k)}\lt\lambda(e,k)`$. Exhaust all finite branch choices subject to the clock, even at provisional oracles. The rule is effective, consistent under extension and includes negative oracle replies. At the final oracle, for each unary language in $`\mathrm{NE}^A`$ choose a program and an exponent covering every input including finite exceptions. A deterministic machine with this fixed index can form the address with a counter, submit it and return its bit in time polynomial in $`\lambda(e,k)`$, hence $`2^{O_e(k+1)}`$. Reject nonunary inputs first if necessary. This gives the first property for the same $A$ we construct below.

For a cap $`p=2^R`$, the total number of summary addresses through the cap is at most

```math
 \sum_{e\ge 1}\left\lfloor R/2^e\right\rfloor\le R .
```

The count alone is too large to hide an $`h`$-bit word when $R$ is quadratic in $h$ or larger. We use the order of dependence. Assign a summary to level $j$ when

```math
 2^j\le\log_2\lambda(e,k)\lt 2^{j+1}.
```

It can query summaries **only at lower levels**, since $`\log_2 t_e(k)\le(\log_2\lambda(e,k))/2\lt 2^j`$. Equalities at the left endpoint cause no exception.

## Successive trials at one length

Challenge an arbitrary deterministic bit machine on $`1^h`$. Suppose all answers through a previous cutoff are fixed. Choose an integer $`q\ge12`$ so large that $`4q^2`$ exceeds that cutoff. Set

```math
 h=4q^2,\qquad N=2^h,\qquad R=2^q,\qquad p=2^R .
```

Then $`\rho(h)\le p`$ since $`h+2\le 2^q`$ by induction from $q=12$. There are at most $q+1$ levels, indexed from zero through $q$. Each word has more candidate raw addresses than $p$ probes for each of up to $R$ summaries and one target run together, since

```math
 \log_2((R+1)p)\le R+q+1\lt 2^h,\qquad
 (R+1)p\lt 2^{2^h}.
```

Start with all new raw bits through $p$ zero. Run temporary trials $`C_0,\ldots,C_N`$ with the same old prefix. At $`C_i`$ the positive words at length $h$ are exactly the $i$ largest words, each with one positive raw address. Recompute **all** summary bits through $p$ in each trial.

To pass from $`C_i`$ to $`C_{i+1}`$, for $i\lt N$, do the following.

1. In $`C_i`$ record the full list of probes along **one** clocked accepting path of each positive summary through $p$. Record also the probes of the deterministic run up to halting or $p$ steps. Use a failure symbol for a malformed result or timeout. This takes at most $`(R+1)p`$ recorded probes.
2. Let $x$ be the $`h`$-bit word of value $N-i-1$. Choose the first $y$ whose raw address for $x$ is absent from the record. Turn just this raw bit on, preserving all previous raw choices. Apply the summary rule anew.

If all levels below $j$ are unchanged across this step, each previously positive level-$j$ summary stays positive. Follow its recorded branch with the same nondeterministic choices. All lower answers agree, every raw probe on that branch avoids the one changed bit and all other probes have constant answers. Induction on the steps gives the identical accepting run. Other branches may behave differently. Similarly, if the entire summary vector agrees, the deterministic result agrees, including failure. This argument allows arbitrary adaptive use of either sign of a reply. It needs only adjacent trials. The chosen branch for a given summary may vary with the trial.

## Counting resets and fixing the oracle

Restrict to the rows $`N/2\le i\le N`$. With no levels inspected there is one consecutive run. Suppose the lower levels split these rows into $b$ maximal consecutive runs of constant lower vector. Inside each run, each of the $`m_j`$ bits of level $j$ can change at most once, from zero to one. Adding level $j$ splits each run into at most $`m_j+1`$ runs. In particular no global monotonicity of higher summaries is assumed. This bounds the number of runs of the full vector. The number of runs of the deterministic output is no larger. With $`b_*`$ denoting the former count we get

```math
  b_*\le\prod_{j=0}^{q}(m_j+1)\le (R+1)^{q+1}
   \le 2^{(q+1)^2}\lt 2^{h-1}=N/2 .
```

But the correct first word in row $i$ has value $N-i$. Its last bit equals $i$ modulo two and changes between every pair of consecutive rows. There are $N/2+1$ rows. Some adjacent pair has identical machine results and different required bits. Take the first erroneous row in this range, counting any failure as an error. Its slice at length $h$ has at least $N/2$ accepted words. Freeze **just this row** through $p$, discarding all other trials. All earlier answers were fixed because each new raw choice was beyond the old cutoff and the summary dependencies decrease strictly in length.

Start at cutoff zero with the empty address negative. Repeat this stage over an effective listing of all deterministic bit programs, each appearing infinitely often. Choose the least eligible $q$ and fix an effective order for all finite choices. The cutoffs increase without bound. Every finite stage terminates, so simulating stages until they cover an address decides $A$. The construction of $A$ itself has no efficiency claim. At each stage no later choice can change the selected slice or the $`p`$-step outcome. Other lengths remain empty, including length zero. This proves the promised structure and unambiguity of $L$.

For each deterministic program there are arbitrarily large selected lengths at which it fails to give the bit within

```math
 p=2^{2^{\sqrt h/2}} .
```

Thus no such program is correct in time $`2^{2^{o(\sqrt h)}}`$. This includes $`2^{O((h+1)^2)}`$ and indeed every fixed polynomial in $h$ in the outer exponent of a single exponential. The chosen coefficient $1/2$ concerns these bit trials. We make no sharp constant claim.

## Output and final-interval decision

From first-word output one reads the last bit, using zero on absence and at length zero. Conversely, to refute a fast decider for this same $L$, run it first on $`1^h`$ as a **binary word**. A negative reply means absence. Otherwise binary search the $`2^h`$ words for the least yes using $h$ further calls, writing all $h$ bits each time even for value zero. At $h=0$ the first test suffices. In the other direction the first word or absence suffices for membership by comparison. Setup, calls, arithmetic, reading and producing the outputs take polynomial overhead in $h+1$ and the running time. Both time classes in the statement absorb this overhead. This is the [final-interval test](https://github.com/amcnamara/research-complexity/blob/eaa4402520b36eeb742822d662dc4bb589f2e7fb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-prescribed/classes.md#one-sentence-suffices) on the language side, with a common oracle only there.

## Existence and parity on the same unary input

On $`1^h`$ guess the word $x$ and run the raw verifier above. This unary nondeterministic linear-exponent machine has exactly

```math
 c(h)=\lvert L\cap\{0,1\}^h\rvert\le 2^h
```

accepting paths, by the one positive address per accepted word. At every nonempty slice the value of the first word is $`2^h-c(h)`$. As length zero is empty here, the last-bit test with its default agrees with $`c(h)\bmod 2`$ everywhere. Existence of an accepting path is in $`\mathrm E^A`$. Parity of the accepting paths of this **same** machine escapes even the larger deterministic time bound above. This deduction uses the final-interval property for the formula and per-word unambiguity for the path count. A single bit of length-dependent advice could supply that unary answer, so the no-advice hypothesis matters.
