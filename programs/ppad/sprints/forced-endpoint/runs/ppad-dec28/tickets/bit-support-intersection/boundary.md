# Which free cases need certificates?

The [normalization argument](support.md) admits a sharper comparison. **No normalization off promise is needed to obtain both complexity-class consequences.** It suffices to require an unsigned witness on disjoint pairs. In contrast, requiring the *absence* of witnesses on disjoint pairs gives a different exact criterion. Both mixed supports can be left completely free in all of the following statements.

Use a deterministic polynomial verifier with a polynomial witness bound. Each accepted word names a bit. For the signed rows it also has a sign $+1$ or $-1$. On a singleton intersection require witnesses, with every one reporting the common bit. In signed rows require total weight one there. The left column below concerns only disjoint supports.

| When neither bit is common | Unsigned existence criterion | Signed existence criterion |
|---|---|---|
| Require at least one witness | $`\mathsf{NP}=\mathsf{coNP}`$ | $`\mathsf{NP}=\mathsf{coNP}`$ and $`\mathsf{NP}\subseteq\mathsf{SPP}`$ |
| Require no witnesses | Always possible | $`\mathsf{NP}\subseteq\mathsf{SPP}`$ |

These are equivalences for the two verifier models. They do not assume any independence or strict separation among the class conditions.

## At least one witness

An unpromised pair with both mixed supports is locally certifiable by giving an endpoint for each colour in each graph. Add a separately tagged dummy bit witness with those four words as its proof. This never changes a promised instance. Invalid syntax and source failures can be covered by their own dummy. Thus the unsigned relation can be made total and the [rejection argument](support.md) gives $`\mathsf{NP}=\mathsf{coNP}`$. Equivalently, on a rejecting restriction path only the disjoint pairs need to supply a witness.

Now take any language in NP. The equality just proved supplies polynomial witnesses for its complement too. For each input, put the two verifier circuits into the fixed matching construction, with the original predicate in $U$ and the complement predicate in $V$. **Exactly one is feasible on every input.** For a signed representation, sum the signs of red witnesses only. On a yes input this sum is one by normalization. On a no input there are no red witnesses. Thus the characteristic function is in GapP. The conclusion $`\mathsf{NP}\subseteq\mathsf{SPP}`$ follows without ever reading the signed weights of unpromised pairs. This is a second deduction, separate from the signed recurrence in the stronger model.

The converse constructions giving witnesses of total weight one on *every* input already suffice.

## No witnesses

Unsigned witnesses may simply be pairs of same-colour endpoints. For necessity in the signed row pair the verifier of any NP language with the constantly false predicate. A yes input gives a promised red instance, and a no input gives disjoint supports. The sum of the signs is therefore the language indicator, giving the SPP condition.

Conversely, assume $`\mathsf{NP}\subseteq\mathsf{SPP}`$. For each bit separately take the witness list of pairs of other endpoints with that label. For every actual pair $w$ of this bit include a positive copy and subtract the gap for existence of an earlier pair of this same bit in lexicographic order. The earlier-pair predicate is in NP. Realize the subtraction with opposite signs and distinct tags as in [the signed converse](support.md). The bit now has total weight one if present and no terms at all if absent. On two mixed supports each bit has weight one, which is allowed. Every term even retains an actual supporting pair. No proof of nonexistence is needed.

## Scope of the distinction

A single graph always supplies a witness after the syntactic fallback, so the first row is necessary for the proposed graph reduction. The second row captures a different relaxation, where every term may be required to carry a genuine common pair. Mixing the two specifications would demand both existence and absence on the same disjoint input. The table makes no claim about a verifier whose output on disjoint inputs is completely unconstrained.
