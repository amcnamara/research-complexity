# Five possible messages versus six

**Supervisor staffing supplement · [chain obligation](../../../../../OBLIGATIONS.md) · candidate.** For pointwise error $1/3$ in the first separate code, one exact second bit and arbitrary finite alphabets, the candidate threshold for linear chain cost is **six first-message values**. Five and six both fit in three fixed bits. The distinction concerns which values the code can use. The conversion depends on the [two-bit argument](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/proof.md) now under review. The six-value example uses the original, much larger input family.

## Statement and cost

Let the domain of a partial Boolean task be exactly $`P(x,z)\land Q(y,z)`$ and nonempty. Write $w$ for the minimum total weight of nonnegative complete rectangles inside $P$ covering every pair of $P$ to weight at least one. Suppose $`D_1(\alpha(x),y,z)`$ has pointwise error at most $e$, and $`D_2(\beta(x,y),z)`$ is exact with one bit. In all protocols only the indicated arguments and public coins independent of the already fixed input are available. Descriptions and local work are free. Charge fixed maximum binary lengths including control.

For a public tape $t$, let $`M_t`$ count the distinct messages of $`\alpha_t`$ over the whole supplier alphabet, including all control. This counts possible values before seeing the input. The following two claims hold with target chain error $1/3$.

* If $`e\le334/1000`$ and $`\mathbb E_t M_t\le501/100`$, then $`D(B(A(x),y),z)`$ can use $`\max(|A|,|B|)=o(w)`$ uniformly over the tasks. For every positive target fraction, the required weight threshold depends only on that fraction.
* For $`e=333/1000`$ there are tasks with $`M_t\le6`$ on every tape, $w=N$ arbitrarily large, and $`|A|\gt N/2^{16}`$ or $`|B|\gt N/2^{21}`$ for every such chain. A chain with lengths three and $N$ exists.

Consequently throughout the common interval of first-code errors the **worst-tape alphabet** threshold is exactly six. The threshold for the mean remains between $5.01$ and six, with the lower endpoint excluded for a linear example.

## Why the mean works

Use the [refinement lemma](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/refinement.md) and the [resampling estimates](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/resampling.md) with the modifications below. Give each tape its own public numbering of the messages. Replace the code by a constant message and default output on tapes with more than $`10^5`$ values. This can increase error by at most $`5.01/10^5`$ on any fixed input. Each retained label can now be sent with 17 bits, so repetitions in the proof cost a uniform constant each. Denote the new counts by $`m_t`$, their mean by $m$ and put $`r=\sqrt m\lt2.2384`$. Finite inputs and outputs allow grouping tapes by their induced maps.

Fix the exact code on a tape correct on the entire finite domain. On questions distinguishing its two labels, convert the first decoder to predict the sign of the true label. This sign is common to all such legal questions at fixed $x,y$. At a fixed observer choose one distinguishing legal observer question per active rectangle as in the parent. Use vectors with $`m_t`$ coordinates on tape $t$, summing inner products within tapes and averaging across them. The supplier indicator vector $f$ has norm one. Every observer sign test has norm $r$. Each true active score has the right sign and magnitude at least

```math
1-2(0.334+5.01/10^5)=0.3318998.
```

The refinement lemma is dimension independent. In particular its transcripts are functions of the inputs and the fixed law. The test tape used for scoring remains fresh even after conditioning on a transcript.

### The event on which signs persist

Use the parent's coarse variables $U,V$, conditional expectation $P_0$ onto $V$ and $`T=P_0^*P_0`$. Subtract the vector uniform on each tape. The squared norm left is $`1-\mathbb E_t(1/m_t)\le1-1/m`$. The parent's spectral series estimate thus gives

```math
\sum_{k\ge1}\mathbb E\|T^kf-T^{k+1}f\|^2
\le (1-1/m)/10 \lt 0.08005.
```

Let $D$ flag suppliers with all changes from step one through the last transition below $0.29$ in norm. Its probability is at least $`1-0.08005/0.29^2\gt1/21`$. On $D$ a later score changes by less than $`0.29r\lt2(13/40)`$. Two consecutive scores of magnitude at least $13/40$ cannot then have opposite signs.

At each refinement move include the flag and estimates of the step-zero and step-one scores in the designated forward block. For $n$ rectangles the same $`O(\log(n+1))`$ probes estimate all these scores to $0.001$ except with probability $`10^{-5}`$. Each individual sample is still a sign. At the stopping move the squared projection gain after this block alone is at most $`10^{-12}`$. Conditioning back on the supplier contracts this change because the block was already determined there. Thus, except with probability $`5.01\cdot10^{-6}`$, every step-one score changes by at most $0.001$ under the extended kernel. Conditional on $D$ the combined failure probability $b$ is at most $`316/10^6`$.

Select a test with opposite estimated signs and both estimated magnitudes at least $0.324$, using a fixed tie order. If there is none, reject in the following auxiliary experiment. Otherwise accept when a fresh test returns the first estimated sign. The selection depends only on the extended observer. The flag is known on both sides, so restricting the extended kernel to $D$ gives the kernel of the conditional law.

Write $p,q$ for acceptance before and after one resampling under this conditional law. The parent's score inequality on each tape, followed by concavity, gives

```math
p-\frac43q\le\mathbb E_t\frac{\sqrt{m_t}-1}{6}\le\frac{r-1}{6}.
```

On an accurate selection, both relevant magnitudes are at least $0.322$ with opposite signs. The conditional contribution is at least $`(7\cdot0.322-1)/6=0.209`$. With conditional selection probability $a$, it follows that

```math
0.209(a-b)-4b/3\le(r-1)/6,\qquad a\lt0.99 .
```

Proceed on $D$ without a selection, an event of probability at least $1/2100$. On accurate estimates any first reversal at magnitude $13/40$ would have been selected or caused another selection. This proves sign persistence on proceeding for every score staying above the required magnitude throughout.

### Returning to the chain

Keep the parent's $`K=10^{10}`$, order of precision choices and sparse budgets. The following are the remaining places where the larger test norm matters.

1. For the fine return argument in [equation (5)](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/proof.md#which-true-tiles-keep-their-scores), a score has conditional variance at most $`5.01\cdot10^{-6}\eta`$ on the good starts. The chance that either of two specified scores deviates by more than $0.004$ is at most $`2(5.01\cdot10^{-6})\eta/0.004^2\lt\eta`$. Thus there exists a returning endpoint good for both. One may choose a different endpoint for each observer. The coarse magnitude there is bounded below by $`0.3318998-0.004-0.001r\gt13/40`$, and returning active pairs have the same sign. The four exceptional events in that argument still cost at most $`4\cdot10^{-6}`$ in total.
2. Require distance at most $0.004$ between the final supplier vector and its observer projection. The spectral distance estimate gives failure probability at most $`1/((2K+1)0.004^2)\lt4\cdot10^{-6}`$. Scores and conflicts change by less than $`0.004r\lt0.01`$. This preserves the parent's deletion thresholds $0.16,0.18,0.20,0.24$ and sign cutoff $0.30$.
3. The independent overlap comparisons have a fixed positive bias even after truncation. Increase their absolute repetition constant to keep total error below $`10^{-5}`$. The sparse encodings and tabulation of the coarse reverse bits are unchanged. For every fixed positive length fraction the two messages eventually fit that fraction of $n$. The fine transcript is used only in the estimates.

The bad events together cost less than $`10^{-4}`$. Guessing fairly on abstention gives distributional advantage at least $`1/4200-10^{-4}\gt10^{-4}`$. Apply finite minimax and round to a public mixture retaining advantage $`1/20000`$. A uniform constant number of repetitions attains error below $1/8$. The parent's sampling of $`\lceil8w\rceil`$ rectangles misses each fixed legal pair with probability at most $`\exp(-4)`$. Taking the intermediate length fraction arbitrarily small proves the uniform assertion.

## Six values with all observer sets

Use the [original restriction family](https://github.com/amcnamara/research-complexity/blob/22a74dbec8575523faf3008000edecd18cd23a1a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/proof.md) with its [checked coloring and chain lower bound](https://github.com/amcnamara/research-complexity/blob/6e5473886198cab2025515d197ab95256459efe5/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-restriction/review.md). Its row set $`J=2^{[N]}`$ has even cardinality. In each slot the normal for observer set $G$ sums all coordinates except $G$. Stack **every** such normal, keeping the empty set too. Over the binary field the matrix is $`C=I+\mathbf1\mathbf1^{\mathsf T}`$. Since $`|J|`$ is even,

```math
C^2=I+2\mathbf1\mathbf1^{\mathsf T}
       +|J|\mathbf1\mathbf1^{\mathsf T}=I.
```

Hence the columns of the block diagonal transformation with copies of $C$ are dual to all the normals. Form the supplier word from the images of these basis vectors under its linear map. The proposed restriction specifies the word except at the single coordinate indexed by the requested slot and $G$. Equality on the visible coordinates is equivalent to equality of restrictions, including for arbitrary false proposals.

Apply the [six-value erasure code](https://github.com/amcnamara/research-complexity/blob/90fd425e508c4a8a246947570935548d04c86dc7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/six_values.md) to this word. True acceptance is at least $3417/5120$ and false acceptance at most $103787/312500$. Both errors are below $0.333$. On acceptance compute the original observer gate times the requested table bit, and on rejection output zero. The existing exact second code and chain lower bound concern the unchanged task. Forwarding the gated table after the same test gives the chain upper bound. The [erased-symbol embedding](https://github.com/amcnamara/research-complexity/blob/1c82382ee9d5fcaa24cb3bfdec61486b562eeaf9/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/erased_symbol.md#reduction) independently explains why five values fail at error $1/3$ on this example.

The transformation depends on allowing the large original input length. In the polynomial-size ordered-pair construction a triple normal is a sum of three pair normals. This basis argument leaves six values open there. For odd row count the all-ones vector lies in the kernel, a direct failure control.

## Evidence and decision

Keep the conversion under review. The author independently reported [slack for five fixed values](https://github.com/amcnamara/research-complexity/blob/8cdc8dfda71397680857039e32e262f1586c592c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/slack.md) while these calculations were in progress. Count that extension once. This supervisor supplement tests the **mean** range, a common error interval and the full-set six-value reduction. The current statement-first review concerns at most four values. It cannot certify these extensions. The later revision appends two checks to the pinned shell script. I compared all five pinned files. The mathematical text and the original Lean source are unchanged. Keep the original pin for the review and treat the added checks separately. The scientific dependency is the dimension-free refinement and graph argument at the linked revision. No independent priority or unrestricted computational consequence follows.

[Python](five_six.py) checks the rational margins, 262,144 small restriction comparisons, four odd-size controls and the earlier erasure recurrence. [Lean](FiveSix.lean) checks the scalar implications and the binary transformation for every finite even row count. The law, conditioning, simulation, basis interpretation and assembly are hand arguments. Run from the checkout root.

```sh
D=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports
python3 -B "$D/five_six.py"
F="$PWD/$D/FiveSix.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
  "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "$F")
```
