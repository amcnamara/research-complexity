# What must the certificate contain?

Use [the length characterization](length.md) with a given coordinate $i$. Withholding the label of a single forced input is a different problem. Work first with **one fixed menu**. The data are $`1^M,i`$, with a clock polynomial in $M+1$. Failure means that the coordinate has an unattained prediction on some typed query of length $M$. On a positive input a short proof must exist. On a negative input no proof may pass. A joint proof may give a list of queries and certify that **at least one** fails. A stronger format may mark a particular failing query. Require soundness of any such assertion about the supplied list or query. Charge all bits. There is no fixed calculus requirement.

## Proofs that need only exist

The following equivalences are for **all** fixed coordinate menus on the low-bit subdomain. Each menu may have its own verifier and polynomial. Each implication from the right to the left also works on the full pair. The reverse implications work there given a full uniform separator to supply the fallback.

* For proofs of the bare length event, a polynomial bound with polynomial-time checking is equivalent to every tally $`\Sigma_2^{\mathrm P}`$ language belonging to $`\mathrm{NP}`$. Deterministic polynomial-time finding and checking instead is equivalent to every such language belonging to $`\mathrm P`$. In each case use $`(L,\varnothing)`$ in [the realization](length.md#realizing-both-sides-without-accidental-extra-failures) for necessity. For sufficiency use the upper bound on $`B_i`$, with an empty extra proof in the deterministic case. Bounded deterministic success on positives suffices because the checker rejects all attempts on negatives.
* For proofs naming a failing query, the exact condition is the following refinement property. For every polynomial-time matrix $A$ with fixed positive polynomial widths for $y,z$, consider the relation

```math
W(1^m,y)\ \Longleftrightarrow\ \forall z\ A(1^m,y,z)
```

It must contain an $`\mathrm{NP}`$ subrelation with the **same domain of lengths**. In other words, retain at least one good row at every positive length and have short proofs of goodness for the retained rows. For necessity, on $`(1^m,y)`$ guess an accepted proof with marked query at $h(m)$ for the one-sided realization. Check its exact tag including $y$. Every accepted marked query has a good row by soundness. For sufficiency take $y$ to be the whole query in the displayed definition of $`B_i`$ in [the upper bound](length.md#exact-characterization), using a type check and the universal no-attainment test. Supply the subrelation proof with the query. The small circuit can always be appended and checked against the printer.

* For proofs giving a list instead, replace the subrelation by an $`\mathrm{NP}`$ relation on $`(1^m,Y)`$ for polynomial-size lists $Y$. Its domain of lengths is the same, and every accepted list must contain at least one good $y$. The same reductions work. In the necessary direction discard unrecognized entries and tags for other coordinates. In the sufficient direction each listed string denotes a potential offending query, and one can drop ill-typed strings. The complement of the joint verifier is a sound separator on the resulting transcript.

An arbitrary accepted list need not identify which entry is good. A proof of a bare event need not identify a list. None of these criteria implies that every good query must have a short proof about **that query**. That last requirement already encounters [the local barrier](local.md#three-verification-statements).

## Finding a list and checking it with one clock

Call a deterministic polynomial-time list successful for $W$ if it prints polynomially many candidate rows on $`1^m`$ and includes a good row whenever one exists. On a negative input no row can be good. There need be no signal of success.

**First consequence.** If every fixed menu has such a list of potentially failing queries for a supplied coordinate, every tally $`\Sigma_2^{\mathrm P}`$ language is in $`\mathrm{coNP}`$. Use a one-sided realization again. On a negative input guess a falsifying $z$ for **each** listed row and verify them simultaneously. This has polynomial total length. On positive inputs some listed row has no falsification. Thus tally $`\mathrm{NP}`$ and tally $`\mathrm{coNP}`$ coincide by complementation within the unary domain, so all these length events also have abstract $`\mathrm{NP}`$ proofs. This argument requires deterministic production of the list without a guessed proof. It does not turn an arbitrary proof finder with no soundness condition into a decider.

**Exact criterion.** The following are equivalent on the easy subdomain, with the universal quantifier over fixed menus or matrices as appropriate.

1. There is a deterministic polynomial-time finder and checker for complete joint proofs at a length, giving lists with at least one failure.
2. The same holds with a marked failing query.
3. $`\mathrm E=\mathrm{NE}`$ and every relation $W$ as above admits a deterministic polynomial-time successful list.

Item 2 gives item 1. Item 1 gives successful lists by exact tag extraction, using a timeout and an empty list on rejected output. The verified length event also puts every tally $`\Sigma_2^{\mathrm P}`$ language in $`\mathrm P`$, in particular all tally $`\mathrm{NP}`$ languages. Encoding a binary string $x$ as the unary integer with binary representation $1x$ gives $`\mathrm E=\mathrm{NE}`$ as in [the unpadding argument](length.md#unpadding-the-exact-condition).

For item 3 to item 2, take a fixed list generator for the failing-query relation of the given menu. The question whether **its** entry $j$ has a counterexample is tally $`\mathrm{NP}`$. Encode $`(M,i,j)`$ by a polynomially bounded unary pairing with polynomial-time inverse, for example iterate the Cantor pairing. Reject indices beyond the polynomial bound and handle absent or ill-typed entries as bad candidates. Recreate the whole list deterministically from $`1^M,i`$, then guess a witness attaining the prediction for that entry. By the same binary translation, $`\mathrm E=\mathrm{NE}`$ implies every tally $`\mathrm{NP}`$ language is in $`\mathrm P`$. Apply this decider to all polynomially many indices. The first good query, if any, can be marked. A verifier can check the index and regenerated query and repeat the same decision. Thus a single clock suffices, including the circuit printer. This check works on regenerated outputs. The local input to an unrestricted checker would contain a freely supplied query of $M$ bits and cannot be encoded by this polynomial unary index argument.

This gives a useful distinction. Being able to decide whether *some* row works at a length does not by itself justify a prefix search. Encoding an arbitrary polynomial-length prefix as an integer may incur exponential unary cost. For comparison, if every tally $`\Sigma_3^{\mathrm P}`$ language were in $`\mathrm P`$, one could test existence and read the bits of the lexicographically first successful row by unary indices. A bit test guesses the row with that bit, checks it universally and requires every earlier row to have a counterexample. This has the three indicated blocks. No such assumption is needed to filter a deterministic polynomial list.

## Charging a variable menu as part of the input

Finally let a **public** binary parameter $f$ specify the two tests in a fixed polynomial-time template. Supply $`f,1^M,i`$, paying time polynomial in $`|f|+M+1`$. The programs are shared across the queries of length $M$ with this parameter. The upper bound on failure is now ordinary $`\Sigma_2^{\mathrm P}`$. No interpretation of uncapped machine codes is needed.

For a lower bound take $f$ to be an explicit circuit $F(y,z)$ with input lists. In the tagged construction take the matrix for coordinate one to be $F$, and the matrix for coordinate zero constantly false. Only recognize the exact templates at the single common padded length $`h(|f|)`$, including a literal copy of $f$. Both programs use the known witness elsewhere. For malformed parameters let both always agree on that witness. A fixed polynomial bounds the new layout for every $f$ of the indicated length. Coordinate zero is always correct. Coordinate one fails somewhere at the target length exactly if

```math
\exists y\ \forall z\ F(y,z)=1 .
```

This gives $`\Sigma_2^{\mathrm P}`$-completeness even with a designated good coordinate. For general polynomial matrices hardwire the binary problem instance into the uniform unrolling. Thus no quantified-formula completeness premise beyond the definition of the class is needed.

* Short polynomial-time checkable complete proofs, even abstract ones, would give $`\mathrm{NP}=\mathrm{coNP}`$ by taking $F$ to be a negated satisfiability instance on $z$ alone. Conversely, that equality gives a short proof for the universal check once the query is guessed. This proves sufficiency even with a marked query.
* Deterministic finding and checking would give $`\mathrm P=\mathrm{NP}`$. Even a polynomial-time **list generator alone** correct on positives suffices here. Use $F$ a satisfiability instance on $y$ alone. Any list containing a failure displays a satisfying row, directly testable from the tags. Conversely under the equality the universal check is in $`\mathrm P`$, existential projection is then in $`\mathrm P`$, and ordinary binary prefixes are allowed as input to that projected test. This gives polynomially many bit decisions to mark a query, with a polynomial-time check.
* Choosing some correct coordinate could always return zero in the one-sided example. For this task instead put $`A_0(y,z)=F(y)`$ and $`A_1(y,z)=\neg F(z)`$ for a circuit on equal-width blocks. At the target length coordinate zero fails exactly on satisfiability, coordinate one exactly on unsatisfiability. Exactly one is good. A uniform chooser across these parameters decides satisfiability. Conversely $`\mathrm P=\mathrm{NP}`$ suffices to decide the two failure events as above for any fixed clocked template and hence choose on the menu promise.

The parameterized lower bounds are about one algorithm taking the parameter as data. They cannot be charged to a single fixed pair of tests given only $`1^M`$. In particular a fixed menu cannot generally encode every binary parameter of a given width by a different polynomially bounded unary length.
