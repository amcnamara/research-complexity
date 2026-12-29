# Preserving a policy on the free inputs

The [affine proof](affine.md) gives $`\mathsf{NP}\subseteq\mathsf{SPP}`$ without constraining a single witness on disjoint or doubly mixed pairs. This note tests the extremes and the intermediate policies. In particular, one can normalize a verifier on the promise while preserving **the signed weight above each old word separately** off promise.

## Tagged copies of an existing list

Start with any polynomial-time list predicate on input $x$ and word $w$. The word length is polynomial and the list need not be printed. Use a fixed unique padding convention. A passing word reports bit $b$ and sign $`s\in\{-1,1\}`$. If the list was unsigned, give every word sign $+1$. On a singleton intersection the old list must be nonempty and report only that bit. Its initial weight need not be one. On each free input it can be empty, misleading, or have cancelling terms of either sign.

Assume $`\mathsf{NP}\subseteq\mathsf{SPP}`$. Write $`A_b`$ for the predicate that the two graphs have a common answer label $b$. For an accepted word define

```math
P=[A_b(x)],\quad Q=[A_{1-b}(x)],\quad
E=[\text{an earlier accepted word reports }b].
```

These are NP predicates, by presenting two actual endpoints or an earlier accepted word. Here and below their indicators have GapP representations by the assumption. If starting with just the scalar for [the affine proof](affine.md), one can instead instantiate its transcript construction on each of these predicates. The three tests use the **old** list and original input. They do not depend on a normalized verifier.

For each accepted word keep one distinguished copy of sign $s$ and add tagged terms with total chosen to give the entire group weight

```math
s+P(1-Q)\big(1-(s+E)\big).
```

This is a prescription for individual signs. Let $p,q,e$ be three lists of signed codes with respective sums $P,Q,E$. Zero scores mean rejection. For any list $f$, use one new positive term and the negatives of the terms of $f$ to represent one minus its sum. For the correction group take a triple of codes, one from $p$, one from that complement of $q$, and one from the complement of the list formed by prepending $s$ to $e$. Use their product sign. A disjoint outer tag distinguishes the old copy. Reject unused padding, rejected component codes and any code projecting to a rejected old word. The represented bit is always that of the old word.

* On a disjoint pair $P=0$ for either reported bit. On a doubly mixed pair $Q=1$ for either reported bit. The total for **each** group is $s$, regardless of its internal cancellations.
* On a singleton every old word has $P=1$ and $Q=0$, so each group has weight $1-E$. Exactly the first word contributes one and all later groups have weight zero. Every term is labelled correctly.

Thus projection recovers exactly the old accepted words on every input, one copy even retaining its original sign. Actual numbers of terms can increase. The result preserves projected words and net signs, with no claim that the literal augmented lists are identical on free inputs.

**Cost.** For input length $N$ let $t(N)$ bound an old word length and let $`p_1,p_2,p_3`$ bound the three signed code lengths at this input size including the old word where needed. The augmented code has at most $`t(N)+p_1(N)+p_2(N)+p_3(N)+4`$ bits besides any fixed presentation headers. The tags select the old copy, the constant in the second list, and the two special cases in the last list. Verifying one code costs one old check, at most three component checks and linear work on the tags and padding. For actual endpoint pairs of total width $W$ in circuits with $R$ total input bits plus gates, checking one pair and comparing two pairs costs $O(R)$ binary gates, including both compositions and labels. Each matching subinstance for an earlier-pair predicate then costs $`O(R\log(R+1))`$ bits, with all output references, names and gate tables. Its transcript has $W$ steps. For other old lists use the circuit unrolling of their polynomial checker. No expanded list has to be materialized.

[Policy.lean](Policy.lean) checks the designated copy, the unit bound on accepted signs, the exact tag sum, the free-case identity and the singleton sum over an arbitrary finite nonempty ordered list. The existence of polynomial representations for the three indicators is the stated class premise or the preceding affine deduction.

## An exact criterion for prescribed coverage

Work over syntactically valid source pairs. They form a polynomial-time recognizable set. Let $D$ be **any specified subset** of descriptions with disjoint supports. Require that on disjoint inputs at least one word passes exactly on $D$. Leave both mixed supports unconstrained. With the original signed promise, this is possible if and only if

1. $`\mathsf{NP}\subseteq\mathsf{SPP}`$, and
2. there are sets $`D_0,D_1\subseteq D`$ with $`D_0\cup D_1=D`$ for which $`A_0\cup D_0`$ and $`A_1\cup D_1`$ are both NP languages.

Here $`A_b`$ is identified with its language of valid pairs. The sets $`D_b`$ may overlap and need no separate membership test. If a policy fixes exactly the set of **bits** allowed to occur on each disjoint pair, with each specified bit required to occur, use the corresponding fixed $`D_b`$.

For necessity apply [the affine proof](affine.md). Take $`D_b`$ to consist of disjoint inputs having a passing word of bit $b$. The union $`A_b\cup D_b`$ can be checked by guessing either an actual common pair of that label or a passing word of that bit. Off the disjoint domain, such a word always has a common label, because either the singleton rule applies or both bits are common.

For sufficiency take an NP verifier for each union. Use its witness and index $b$ as the old word. On a singleton the only available index is the correct one. On disjoint pairs it has the specified coverage. The tagged construction now normalizes it without changing the projected support. This shows exactly where additional restrictions on a free policy enter. Without any prescription one can take $`D_0=D_1=\varnothing`$, since the two languages $`A_b`$ already have polynomial witnesses.

## Two proper subsets, two tests

**An easily certified subset.** On disjoint inputs require coverage precisely when the two label output gates are constant tables zero and one, respectively. This syntactic test itself guarantees disjointness. Take $`D_1=D`$ and $`D_0=\varnothing`$. Both union tests are in NP with no extra class assumption. One can give the recognized disjoint descriptions a false positive, an opposite-sign pair, or a fixed list containing both signs and bits, since these descriptions are recognizable and never promised. There are also disjoint descriptions with nonconstant final gates, for example copies of the same two constants. Thus this is a genuine mixed policy.

**A subset that contains a padded copy of every test.** Mark a pair syntactically if each label has a final copy gate. Require coverage on disjoint inputs exactly when marked. Adding a final binary gate that copies its first argument and ignores the second preserves all labels. It adds one table and two names per label, with at most a one-bit increase per name if a width boundary is crossed. It is a polynomial-time operation preserving all source and endpoint conditions. Marked and unmarked disjoint descriptions both exist.

The latter policy implies $`\mathsf{NP}=\mathsf{coNP}`$ as well. Apply the [certificate proof for covered pairs](https://github.com/amcnamara/research-complexity/blob/8e4761553620df2e007de65dbb42297246a7549f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-support-intersection/support.md) after inserting the copy gates in each matching query. On a restriction with two dead children the marked pair is disjoint, so it has a step witness. A rejecting path exists at every dead root by induction. A live root cannot have a rejecting path, since any available step preserves liveness. This gives polynomial rejection certificates with no need for a term at a doubly mixed pair. Conversely if $`\mathsf{NP}=\mathsf{coNP}`$, disjointness is in NP as the complement on valid pairs of the existence of a common pair. Hence the marked subset is in NP, and the union criterion applies under the additional SPP containment.

The always-covered case follows by the same argument with no marker. The never-covered case and the completely free case each have exactly the SPP criterion. These equivalences do not assume that any of the class conditions differ. All are statements about verifiers. The [mutual routing requirement](https://github.com/amcnamara/research-complexity/blob/8e4761553620df2e007de65dbb42297246a7549f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-support-intersection/routing.md) remains separate.
