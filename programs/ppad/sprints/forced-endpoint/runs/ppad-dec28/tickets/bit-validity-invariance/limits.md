# Two sparse lists and the role of a certificate

## Full inputs

Use the [exact model](sparse.md#model). A length is bad for test $i$ when some eligible request of that length returns a bit unattained on the valid names. A typed request has width $n$, charged prefix and suffix counts $g,s$, and total bit length $M$. Write $`D=(M+2)^3`$.

For any two fixed polynomial-time tests, the two failure languages lie in tally $`\Sigma_2^{\mathrm P}`$. Guess the whole request, verify its syntax and source, and exclude the following with one universal block.

* A false advertised verification result at a raw word.
* A list of $D+1$ distinct invalid names, checked by direct composition.
* A valid name carrying the predicted bit.

The menu promise is precisely disjointness of these two languages. Equivalence of the tests on the designated inputs is a hypothesis on the two programs. It does not have to be certified on each request.

At every miss let $c$ denote the forced bit, let $Z$ be the set of invalid names and let $U$ be the set of names disagreeing with $c$. Then

```math
U\subseteq Z,\qquad |Z|\le D,\qquad\space
R=1-\mathbf 1_Z,\qquad C=c\oplus\mathbf 1_U . \qquad (5)
```

Conversely for these tables, predicting $1-c$ is a miss. For fixed $M,n$ and lists $Z,U,c$, the prediction is independent of the implementation **if an eligible implementation exists**. The common bit is well defined because there is a valid name. One can guess the two lists in polynomial time. This fact leaves the implementation question open.

Here are two different sufficient conditions for tally $`\mathrm{NP}`$.

1. For programs seeing only $M,n$ and evaluations of $R,C$, it suffices to have a polynomially verifiable certificate that **some** pair of maps with genuine verification and the stated predicate fits at the specified $M,n$ for (5). Simulate the programs by list membership. Even adaptive calls are reproduced by induction. A witness to this certificate need not identify a fitting print.
2. For programs reading arbitrary syntax, it suffices to have a polynomially checkable relation retaining **one actual representative** of each representable tuple in (5). Verification must guarantee eligibility, the length and width, and agreement with the two lists on the entire cube. Run the test on that representative. By invariance a successful certificate exists at every miss. There is no need to prove equivalence of the unknown original maps to the representative. This condition still works if the guarantee covers just one missed tuple per bad length and coordinate.

The question leaves both certificate hypotheses open. A bare decision certificate in the first item need not tell a syntax reader which reply to simulate. A deterministic polynomial-time finder and checker for a sound and complete proof of failure would put that length event in $`\mathrm P`$ by truncation.

## Exact characterization with one available representative

For a precise restricted result, assume the programs observe only length, width and evaluations as in item 1. Suppose that at each bad length for a given coordinate, **some** missed eligible input has both properties below.

* Its nonempty invalid list lies in a face specified by a one in some coordinate and a zero in another.
* Its predicate can be printed in the $s$ available suffix gates with raw inputs, constants and the verification output as its only external signals. This representative uses some legal split of the length, with no additional space assumed. For the upper bound require that the predicate is masked to the forced bit on valid names by construction. More precisely, it has the form $`c\oplus((\neg R)\land H)`$ with a suffix description of $H$ using at most $s-1$ gates and the final truth table absorbing both polarities.

Every disjoint pair of [form (1)](sparse.md#charging-an-exact-sparse-circuit-inside-a-validity-invariant-test) is realized by this class up to one common padding. Indeed the printed positive examples in [the construction](sparse.md#the-two-tests) have both properties. This only asserts existence of such a miss. The tests are defined and invariant on **every** eligible implementation, including off the face.

Conversely, take the tally length $`1^M`$ and guess $n,g,s$, the two face positions, an explicit nonempty list $Z$ in the face of size at most $D$, the bit $c$, and the small suffix specification above. All integers are bounded by the input length up to the polynomial list bound. Check the exact bit count and syntax. Simulate the coordinate program with $R$ given by list membership and $C$ by that suffix. Reject the row unless the program predicts $1-c$. This is one polynomial-time printer. Return $Z$ and threshold $g$ for (1). The two face conditions ensure at least two essential variables in the indicator, since flipping either bit at a member leaves the list.

On a true row of (1), complement the last gate and lift the resulting verifier by [the two map references](sparse.md#realizing-a-validity-function-at-no-additional-gate-cost). Fill any leftover prefix gates and use the guessed suffix. This is an eligible miss. Conversely the hypothesized representative of a miss supplies an accepting guess since its actual verification circuit fits $g$. Thus in this class the two languages themselves are of form (1), with no extra padding needed in the upper direction.

The precise obstruction in this class is therefore an existentially selected list with a threshold on the **entire** circuit for its indicator. The class has a universal tally $`\mathrm{NP}`$ upper bound exactly if every language of (1) is in $`\mathrm{NP}`$. For necessity pair with the empty language and unpad. A sufficient uniform condition is that the ordinary binary problem of testing a given list and unary threshold be in $`\mathrm{NP}`$. Universal polynomial-time orientation of this class is equivalent to polynomial separability of every disjoint pair in (1). These statements distinguish the unary projection from a binary-input circuit minimization problem.

## Checking a particular representation can cost more

The need to certify a replacement depends on what is given as evidence. Even with a singleton invalid set in a known face, testing whether a **given** predicate equals its proposed sparse table is $`\mathrm{coNP}`$-complete in the ordinary variable-input formulation. Let $F$ be a Boolean circuit on $m$ bits. Take a fixed singleton $Z$ in a two-coordinate face, with $m$ additional raw bits. Print $R$ as the complement of the point indicator and use the free map construction. Let the given predicate be the OR of the point indicator and the value of $F$ on the last $m$ bits. It equals the proposed indicator on the cube exactly when $F$ is unsatisfiable, since every assignment to the last bits also occurs off the face. A counterexample is one word. At this very same length a representative **of the proposed table** always exists by complementing the verification signal in one suffix gate and filling idle slots. This distinguishes verification of the submitted print from finding an available print. It gives no hardness conclusion for existential length events.

Even checking the claimed validity function of a submitted graph can incur this cost. Retain the advertised $R$ just described. In the free map construction feed $`R'=R\land\neg F`$ instead at the successor's second coordinate, with $F$ also gated by the face condition and by exclusion of the listed singleton. Use one further independent raw bit to ensure a point outside the singleton on the face for each assignment. The modified maps have actual validity $`R'`$ by the face proof. They satisfy the source condition irrespective of $F$. The advertised verification signal is genuine if and only if the original circuit is unsatisfiable. Again a mismatch has a one-word certificate. Domain membership including the polynomial invalid bound is in $`\mathrm{coNP}`$ as above. On the unsatisfiable inputs the bound holds. On the other inputs the false verification result alone invalidates the print.

## When the budget alone supplies a certificate

Consider arbitrary invariant programs as in item 2 of the first section. A useful case is where every bad length for the given test has a missed implementation whose nonempty invalid list lies in a two-coordinate face and whose **total** gate count is at most $`n+c_0\lceil\log_2(M+2)\rceil`$ for a fixed $`c_0`$. Then the failure language is in tally $`\mathrm{NP}`$. Indeed, rewire just the map references using the actual $R$ result as above. This leaves every prefix and suffix gate unchanged. Guess those lists of gates, including a reference for $R$ and one for $C$, and prescribe the map outputs by the free construction. Check the exact length. Certify $Z$ and the exceptional list of $C$ by the following count, then run the reader on the actual new print.

For a nonempty proposed fibre of at most $D$ words, trim the relevant output cone. If $m$ gates use $a$ distinct raw bits and $h$ constants then $`n-a\le\lfloor\log_2 D\rfloor`$ is necessary, since unseen bits are free. The total uses beyond one per nonroot node are

```math
2m-(m+a+h-1)=m+1-a-h\le 1+c_0\lceil\log_2(M+2)\rceil+\lfloor\log_2 D\rfloor .
```

Thus at most this many nodes have repeated uses. Reject violations before counting. Iterate through their Boolean values. Cut all outgoing edges of those nodes and substitute the guessed constants, retaining each node as a root required to give its guess. Count assignments in the resulting disjoint trees by computing the pair of counts for zero and one at each gate, multiplying the counts from the two children and adding by table output. Multiply root counts, sum over the guesses and restore the factor from unseen bits. Each assignment has a unique correct guess. This also covers a zero-gate root directly. All arithmetic has polynomial bit cost. Check the individually verified list entries against the exact count. For an empty exceptional list of $C$ just use a constant reference as the candidate representative. A case of empty $Z$, if included separately, has constant $R,C$ at a miss. For width at least two, $`S(u,v)=(1,0)`$ and $`P(u,v)=(0,u)`$ preserving other bits give all names valid with no gates. At width one directly check both words.

This adapts the [single-cone count](https://github.com/amcnamara/research-complexity/blob/39fac30d14077b94d3ae469ddd1ef2e3f7d6e532/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-length-space/scope.md#charging-a-separate-predicate) to proving **eligibility as well**. The face condition is doing work here. Verifying a small cone for a proposed $R$ alone would leave both compositions of arbitrary supplied maps unchecked.

## Choosing one index

At length $M$ a chooser must return one on $`B_0`$ and zero on $`B_1`$, with either value allowed elsewhere. Thus for any fixed menu, polynomial-time selection from $`1^M`$ is exactly polynomial separability of this pair. One unrestricted advice bit per length always suffices. The bounds below apply to the entire domain.

* Polynomial separability of all disjoint tally $`\Sigma_2^{\mathrm P}`$ pairs suffices for choosing for every menu.
* Such universal choice implies polynomial separability of all disjoint pairs of form (1), hence of all disjoint tally $`\mathrm{NP}`$ pairs. In binary terms this implies separability of every disjoint $`\mathrm{NE}`$ pair in $`\mathrm E`$. Encode $x$ as $1^m$ with binary $m$ equal to $1x$. Writing the tally input and running any fixed polynomial in $m$ cost $`2^{O(|x|+1)}`$, with the converse bound too. In particular $`\mathrm E=\mathrm{NE}\cap\mathrm{coNE}`$ follows by taking a language from the intersection and its complement. The same argument cannot insert the complement of an arbitrary $`\mathrm{NE}`$ language on the other side without an additional hypothesis.
* If all disjoint tally $`\Sigma_2^{\mathrm P}`$ pairs are realized, universal choice would imply $`\mathrm E=\mathrm{NE}`$ by the [stronger unpadding argument](https://github.com/amcnamara/research-complexity/blob/4128eea6056f6998d40494e911a0a90b56beac7b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-calibration/length.md#unpadding-the-exact-condition). If every failure language is in tally $`\mathrm{NP}`$, separability of all disjoint tally $`\mathrm{NP}`$ pairs is also sufficient. These implications are conditional.

One uniform machine can evaluate $C$ at the first valid name on this bounded domain, independent of either proposed test. The scan needs at most $D+1$ names and the same witness is used to evaluate the predicate. This does not choose one fixed index throughout a length. Conversely the full canonical pair puts no such bound on invalid names. There is no implication here excluding all polynomial-time separators of that pair.
