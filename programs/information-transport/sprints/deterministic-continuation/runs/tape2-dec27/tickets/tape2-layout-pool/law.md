# One selection for all the tests

Fix the exponent, and if using the fine comparison fix $`0\lt\varepsilon\lt1/4`$. There is **one** assignment of a genuine NO to every original seed, at Hamming distance at most $33Z$ in the suffix. It has the following simultaneous guarantees for each fixed exact machine at all sufficiently large lengths.

* Except on original seed mass $`2^{-\Omega_{\mu,\varepsilon}(H)}`$, each of the two actual executions from the common zero-half cut uses $`\Omega_{\mathcal M,\mu,\varepsilon}(B\sqrt S)`$ work moves. The bounded-load changed-site assertion of [the global density stops](pool.md#marginal-and-protected-work) also holds there.
* **On every seed**, the selected negative, if it reaches [the tagged layout](trace.md#what-counts-as-an-eligible-cut) at marker arrival, uses $`\Omega_{\mathcal M}(ZQ)`$ subsequent moves through rejection. This is stronger than $`\Omega_{\mathcal M}(ZL)`$. No read cap applies. At a single designated cut with literal pins alone and bounded copies it also has [many distinct heavily crossed edges](edges.md). The single-cut assertions extend to [symbols computed from local windows](local.md).
* The same negative supports the menu and product comparisons below. In particular the marker charge applies to *any* qualifying profile at once. A new negative is permitted in making this law. No inference about the previous first qualifying negative follows.

## Order of choices

First fix the machine enumeration of [pool.md](pool.md), including both constant conventions. Fix also a countable list of comparison rules. At a length include the first $n$ rules for each included machine, and always include marker arrival. This second list can include every finitely described uniform recovery convention. A single cut can follow arbitrarily expensive preparation. The rule need not be decided by a test inside the machine. It specifies a real configuration of the given run, when defined. Every fixed convention in the list is eventually included. Neither the machine nor the run gets a length signal, a rule index or a seed.

One rule can specify a whole permitted menu and the predeclared families for extra data. These can be functions of the length, machine, planting and profile. In particular include the rule taking every cut through $`\lfloor2^{Z/8192}\rfloor`$ post-marker moves. The size bound is on the menu for **one** comparison input. Also include the [total marker bill test](limits.md#placement-codes-and-cuts) even for unrestricted later points. No list of physical layouts is needed. At marker arrival the assertion for the original literal condition is simultaneous over all eligible layouts, even if they have no uniform description.

Next use the [shared interval construction](pool.md#simultaneous-mixture) with
$`\alpha=\min(2^{-16},\varepsilon/4096)`$. Fix its parameters before the seed draw. On a good seed take its one set $U$ of $m$ disjoint intervals of whole chunks, $M=mH$ positions, and the one product $`\mathcal P`$ of replayable choices. On an exceptional seed take the first $M$ suffix positions and the entire cube there. This last replacement uses the permission to reselect even the fallback negative. It gives a marker test on these seeds without promising the earlier expensive-read alternative there. In both cases
```math
32Z\le M\le33Z,\qquad
\log|\mathcal P|\ge M-\min(Z/512,\varepsilon Z/32).
```

## Remove words by absolute counts

Work **inside the same ambient cube** of these $M$ positions. Count the following disallowed words even when they lie outside $`\mathcal P`$.

| Reason for removing a word | Upper count per test |
|---|---|
| Any YES even with free constants | $`2^{8Z}`$ |
| Some eligible quick rejection under one rule in [the menu comparison](trace.md) or its total marker variant | $`2^{M-Z/32}`$ |
| Too few [heavily crossed edges](edges.md) at a single designated cut, or too little total motion there with arbitrary finite copying, including [the local extension](local.md) | $`2^{M-Z/32}`$ |
| Eligible quick rejection for [the fine grid](rates.md#joint-price-of-cut-rule-and-summary) with common rule and product labels | $`2^{M-\varepsilon Z/4}`$ |

Each comparison count already includes **all** lists of up to $`\lceil33Z/Q\rceil`$ distinct suffix chunk names containing all true changes, and every feasible profile on such a list. A zero row may be included even off $U$. The claims concern the actual base $P$. They do not condition on either a uniform arrangement at a given profile or an independent draw of the names. For the edge test take every integer copy cap $`a\le Q/n^2`$. Even with this union there are only $`2^{O(n)}=2^{o(Z)}`$ tests. Thus the total removed is at most
```math
2^{8Z}+2^{M-Z/32+O(n)}+2^{M-\varepsilon Z/4+O(n)}
\ \lt\ |\mathcal P|/2.
```

Select the first remaining word in binary order with all earlier ties fixed. Its label is NO with either constant convention and it has the promised properties by exclusion. This is a mathematical existence construction. The tests may use the actual executions and semantic selection of all exact machines. There is no runtime upper bound on forming the law. The planted seed marginal remains uniform without deletion. The one exceptional event for the earlier movement alternative is exactly the one used to build the large product.

## What if the cut rule is not listed?

There is also one distribution obtained by choosing **uniformly among the same survivors** separately given each seed. Everything above holds for every draw of the additional choice. Moreover fix any one other possibly nonuniform menu rule satisfying the stated size conditions, prior to the draw. For any seed, the conditional probability of a quick qualifying rejection for this rule is at most
```math
2^{1-Z/32+\min(Z/512,\varepsilon Z/32)}.
```
For the fine comparison replace $Z/32$ by $`\varepsilon Z/4`$. These are bounds for the *additional randomness* in the selection conditional on each seed. They follow by dividing the same absolute counts by the surviving size. They are not a simultaneous assertion over all unlisted rules. [The all-target comparison](limits.md#the-boundary-for-arbitrary-late-conventions) explains why a deterministic choice should not be advertised for every externally specified unbounded later time. For the actual arrival, none of this additional randomization or indexing of conventions is needed.

## Resource boundary

For each branch charge preparation from blank, suffix work through marker arrival, any further work leading to the designated cut, and the continuation to halt. These are disjoint time segments within that execution. The lower bounds from the shared zero-half cut may already charge the later crossings. In the expensive-read alternative, the read and the later bound are disjoint. In the other alternative use the larger overlapping charge. Never add a YES branch to a NO branch. Movement lower bounds give time lower bounds but no corresponding count of edits.

The [normalized one-head layout](https://github.com/amcnamara/research-complexity/blob/cb1f05a645d0f8c70f54a65a6ac82886f7181211/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-witness/recovery.md#make-a-literal-cut-at-the-previous-recovery-cost) is a nonvacuous example reaching the designated cut on these changes. Its read can already cost $`\Theta(BQ)`$. The new lower bound remains $`ZQ=O((SL)^{3/2})=o(B)`$ in the stated exponent range. It localizes compulsory extra work on a negative even in this expensive-read case. It yields no larger unconditional exponent. A guessed path need not present the same cut data or use the replayed rejecting path. The proof uses deterministic reachability throughout the comparison slice.
