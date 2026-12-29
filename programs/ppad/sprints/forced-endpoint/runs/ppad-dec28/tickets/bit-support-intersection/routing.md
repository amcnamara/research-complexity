# What would turn signed witnesses into one graph?

For the common-bit promise, [total signed certificates](support.md) have the right counting law. The extra requirement can be expressed as a bijection with a polynomially computable inverse **after adjoining the same set to both sides**. The size of this set as a collection of words can be exponential. The costs that matter are the word length and the circuits describing the set and the bijection.

## Exact equivalence

For each full input description use words of polynomial length, including a reserved zero word $s$. Give uniform polynomial-size binary circuits for the following data, constructible in deterministic polynomial time.

1. Disjoint sets $`E_-,E_+,H`$ away from $s$, with a bit label on $`E_-\cup E_+`$. Every word in that union must give the common bit on promise. Treat negative and positive words as individually named witnesses, even if their labels coincide. The set $H$ contains the additional words.
2. Maps $f,g$ restricting to inverse bijections

```math
D=\{s\}\cup E_-\cup H\ \underset{g}{\overset{f}{\rightleftarrows}}\ B=E_+\cup H .
```

Require these structural conditions on every input, with no restriction on labels outside the promise. There is then automatically a signed certificate of total weight one, since $`\lvert E_+\rvert=1+\lvert E_-\rvert`$. Conversely, a signed verifier can name its terms by fixed-length padded words containing bit, tag and certificate. The condition at issue is existence of a suitable choice of terms **with** the displayed inverse maps. It does not ask for such maps for every choice of terms.

**From a graph.** First replace any syntactically invalid or source-invalid output by a fixed valid edge. A promised input never needs this replacement. Take $`D=\{x:P(S(x))=x\}`$ and $`B=\{x:S(P(x))=x\}`$. The restrictions of $S,P$ are inverse. Put $`H=D\cap B`$, $`E_+=B\setminus D`$ and $`E_-=(D\setminus B)\setminus\{s\}`$. Thus the certificate condition holds, using the first bit of each word. A target with $m$ bits and locality $K$ has two lists of $m$ tables. At fixed $K$ each table takes a constant number of binary gates with the printed names as direct references. The two domain tests take $`O_K(m)`$ gates including equality. Headers, all names and tables use $`O_K(m\log(m+1))`$ bits.

**To a graph.** Define $S=f$ on $D$ and $P=g$ on $B$, with a self proposal outside each respective domain. For a tail in $D$ its prescribed edge is mutual, and every head in $B$ is obtained this way. At a word of $`D\setminus B`$ the self predecessor cannot be mutual since its successor lies in $B$. The symmetric argument applies to $`B\setminus D`$. The two self proposals outside $`D\cup B`$ give just a loop. In particular $P(s)=s$, $`S(s)\ne s`$ and $P(S(s))=s$. All of $H$, including any cycles, is balanced. The precise other endpoints are $`E_-`$ as sources and $`E_+`$ as sinks.

For $a$ word bits and $`g_0`$ total gates for membership, maps and label, the two multiplexers and flags cost $O(a)$ additional gates. Apply [the labelled circuit encoding](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/two.md) once. With $`r=a+g_0`$ this gives locality two, $O(r)$ bits per vertex and $`O(r\log(r+1))`$ bits including all wiring and tables. Its [independent check](https://github.com/amcnamara/research-complexity/blob/aa590aa95730184a9e502180db0488ef9d6131aa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-two/review.md) covers that earlier encoding. The present reduction has no independent verification credit.

## A short path would impose a stronger condition

If a fixed polynomial bounds the number of $H$ words on the path from $s$, the above description would imply $`\mathsf P=\mathsf{NP}`$. The path cannot repeat before leaving $H$, since inverse uniqueness would propagate a repeat back to $s$, which has no incoming edge. Its first word outside $H$ after the initial step belongs to $`E_+`$. Its label is consequently a deterministic polynomial-time completion on the promise, by the polynomial bound on the successive applications of $f$. One can impose the same time limit off promise. The [classical Cook reduction to xSAT](https://eccc.weizmann.ac.il/report/2005/018/download/#page=19) and [the fixed matching comparison](support.md) give the consequence. The number of detached words on other paths is irrelevant.

Conversely if $`\mathsf P=\mathsf{NP}`$, the red-common predicate is polynomial time, and a fixed single edge with that computed label suffices. Thus even polynomially many neutral words on the distinguished path give exactly this stronger condition. This leaves open an exponential number of steps on polynomial-length words.

[Routing.lean](Routing.lean) checks extraction of the partial bijection and both port identities for the self defaults. It also checks the three source equations and the exact endpoint types. `extract` reports no axioms. `Ports.valid` and `Ports.endpoints` report `propext`, `Classical.choice` and `Quot.sound`. Circuit prices, the separate encoding and the time implication are outside this check.
