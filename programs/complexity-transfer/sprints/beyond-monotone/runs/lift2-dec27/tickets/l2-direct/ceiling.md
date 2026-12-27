# The last two ranks of the explicit recursion

Use the [same model, fixed partition and return count](returns.md). At cap $`P^8`$ one can sharpen the interval ceiling for the actual [guarded recursion](groups.md#separate-directly-on-the-boundary). **Every interval has effective width at most eight, except the last which can have width at most nine.** Only the rank guard in the second test below uses any answer beyond the earlier empty-list test. Both tests start on legal positives. This does not give a lower bound against redesign that removes the assumed returns.

Let $`h=\lfloor\max(1,a)\rfloor+1`$. For all large orders $`\binom{D/2}{h}\gt P^a+P+2`$, since $`D\ge\alpha v`$. Suppose an interval with start $u$ has effective width at least $h$, intersecting with $`[0,D]`$ first. The explicit recursion exposes the $h$-fold returns even when their remaining width is zero. At width zero it uses exactly the nonempty guard and the test for rank at least $u$. Continue to require only one designated end per crossing edge and one answer for each unordered $h$-set.

1. If $`u\le D-h-1`$, use the [empty-list test](returns.md#an-output-count-for-a-specific-recursion) unchanged. There is room to keep the $h$ pins of $S$ and the additional contradictory pin on $`f\in T\setminus S`$, while freeing $u$ external incidences. With the assignment still present the return for $S$ is one even at width zero. The return for $T$ is zero by emptiness. An empty row also has a legal Bob cover by using all slopes zero and making just its vertex fail identically.
2. If $`u=D-h`$, start with zero on all edges and free **all** crossing incidences except the designated ends in $S$. This positive has rank exactly $u$. The $S$ restriction leaves it unchanged. Every other $h$-set $T$ pins at least one further free end. Its restricted word is still positive and nonempty but has rank strictly below $u$. Its return is zero **by clipping**. Only this recursion imposes the clipped answer. The separator itself must accept that positive when given it as an original input. The rank guard is essential to this particular distinction.

In either case the $`\binom{D/2}{h}`$ returns are pairwise different on the original interval, contradicting the wire count. Thus a width at least $h$ forces $`u\ge D-h+1`$. It can only be the last interval, and must have effective width exactly $h$. There the $h$ pin equations alone force rank at most $`D-h`$, so those terminal returns could all be zero. The counting test genuinely ends here.

Consequently for a partition into at most $`2^k`$ intervals selected by $k$ NOTs,
```math
D+1\le (h-1)2^k+1,\qquad
2^k\ge \frac{D}{h-1}.
```
At $`a=8`$ this gives $`2^k\ge D/8`$. Even discarding the clipping test in step 2 but retaining the empty-list and unchanged-rank requirements down to depth $h$, the same counting of the remaining $`h+1`$ ranks gives $`D+1\le(h-1)2^k+2`$. For a model exposing no depth-$h$ returns at width $h$, keep the earlier [weaker conclusion](returns.md#consequence-for-a-fixed-cap).

[The first replay](groups.py) already tests every $`u\le D-h-1`$ in its empty case. [The additional replay](ends.py) covers the second case and the exceptional top interval. The [earlier injection lemma](Returns.lean) takes the separating test values as inputs. [The final inequalities](Final.lean) check the two possible widths at $`h=9`$ under the preceding exclusion. The construction of the separating inputs and the counting of intervals are hand arguments.
