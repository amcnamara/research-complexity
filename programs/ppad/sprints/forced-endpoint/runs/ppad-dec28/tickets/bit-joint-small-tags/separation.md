# An oracle with the exact-three rule but no joint rule

**Theorem.** There exists a single bit oracle $O$ with both of the following properties.

1. For every printed oracle circuit, above any proposed satisfying assignment one can check in deterministic polynomial time whether it is picked. Exactly one is picked whenever there are exactly three satisfying assignments. No unsatisfying assignment is picked. This gives signed normalization with at most three passing tags per genuine common pair, retaining the original copy on **all** inputs.
2. Every uniform polynomial time verifier of polynomial tag length that normalizes on both one and three common pairs, respecting genuine projection, incurs at least $`2^n/\mathrm{poly}(n)`$ passing tags above a single explicit pair on **doubly mixed inputs with exactly half of the raw indices marked**, infinitely often. Here $n$ is raw address length and the polynomial may depend on the verifier. Input size is $`O(n\log(n+1))`$ bits for $`n\ge2`$.

The verifier in the second clause has full access to the printed descriptions and to the same oracle as the first. It can invoke the selector on redesigned predicates, even predicates that themselves invoke the selector. There is no restriction on auxiliary circuit syntax beyond uniform polynomial costs. A computation may guess a tag to be checked, including other words, with a separate deterministic run for every candidate. All net weights on free inputs are unconstrained. The lower bound does not require retention, and only uses the new list above the word in question. Thus it applies also to a transformation required to retain each original with its sign.

## A fixed printed input at each arity

Use the [previous three-pair test](https://github.com/amcnamara/research-complexity/blob/83a856aaffdab7ce7c8d88ea47cf025d5470f572/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-free-tags/three.md). The following description recalls its full behavior. Use oracle gates in both circuit construction and verification, with every query wire named. At raw arity $n$ define

```math
N=2^n,\qquad I=\{0,1\}^n,\qquad A=\{i\in I:O(0i)=1\}.
```

Each graph has two ports per block. The all-zero block is active. On active blocks $S$ sets the last bit to one and $P$ sets it to zero. Inactive blocks flip that bit in both maps. So the all-zero vertex is a valid source with $P(0)=0$, $`S(0)\ne0`$ and $P(S(0))=0$. Every nonzero active vertex satisfies exactly one of the two mutuality tests and is an answer. Inactive blocks are two-cycles without answers. Signs are $-1$ for source ports and $+1$ for sink ports. Nonroot block names start with one. Inactivate unused or noncanonically padded names.

On the left add a block for each $`i\in I`$, active just when $`i\in A`$. Its source port bears the baseline colour $b$. All other answers, including the root sink, bear $1-b$. On the right the root sink has colour $b$. Add blocks indexed by four strictly increasing indices, active exactly when all four are marked. Both their ports have colour $1-b$. The two root sources can be labelled zero. Either $b$ works.

The complete old words are the ordered pairs of genuine answers with equal label and product sign. There is one pair $`w_i`$ of colour $b$ for each $`i\in A`$, pairing the left source to the right root sink. Its sign is negative. Switching the baseline port to the left sink gives a positive control with identical counts. For $`r=\lvert A\rvert`$ the opposite colour contributes $`2(r+1)\binom r4`$ pairs. The empty row is disjoint, sizes one and three give singleton intersections with exactly that many words, and from four marks onward the input is doubly mixed. No correctness assumption at size two is used.

The marked row itself is external. Every world at the stage gives the **same** printed predicate and graphs. The circuit uses a constant number of oracle gates of $n+1$ input wires, comparisons and $O(n+1)$ further binary gates, inputs and output references. Charging all wire names, headers and constant truth tables gives the claimed description bound. The word $`w_i`$ and its local data are unchanged across worlds containing $i$. This is not an input model in which the truth table of the entire row is supplied.

## Finite stage contradiction

Use the legal prefixes from [the coupling construction](coupling.md). The first property holds for every such completed oracle by a single query to the block for the circuit evaluation verifier. For pair inputs use the verifier of the two endpoints and label equality, then correct each retained sign to the pick bit. On other sizes, in particular on a singleton, a block is allowed to pick nothing.

Fix any clocked candidate for the second property after any earlier frozen prefix. Choose $n$ large and take $H$ the polynomial bound covering every candidate computation and address length, including those on malformed tags and rejected words. It includes inspection of the printed instance and any shared setup. Take $`H\ge n+1`$. Prepare the active row and the legal extensions through $H$. Write $h,F,Q,C$ as in [the packing lemma](packing.md). Put

```math
R=HF+2C,\qquad
p=\left\lfloor\frac{N-1}{12 R}\right\rfloor.
```

All overheads in $R$ are polynomial in $n$ for this fixed machine. We may assume $`p\ge1`$ and $`(p+1)HF+3\le N-1`$, since $`pHF\le(N-1)/12`$ and $HF$ is polynomial.

### Sufficiency of a cap at one fixed density

Suppose the candidate is correct on all singleton intersections of size one or three in all these extensions. Assume also that for **every** extension with exactly $N/2$ marks the passing count above each $`w_i`$ for a marked $i$ is at most $p$. There is no cap assumption at any other density.

First, this cap applies to every smaller row too. In a world $U$ of $`r\le N/2`$ marks, suppose $p+1$ distinct tags pass over the same $`w_i`$ for a marked $i$. The union of the $`D_U`$ footprints of all addresses read along these paths has size at most $(p+1)HF$. At least $N-r-(p+1)HF$ unmarked indices remain outside that union. For large $n$ this is at least $N/2-r$. Add $N/2-r$ such indices and take a compatible extension over $U$. Each path sees all the same answers, including any shared setup and sign computation. The fixed printed graphs and $`w_i`$ are unchanged as strings. This violates the assumed cap.

Second, the packing lemma needs only rows of size at most $N/2$ at these parameters. Its old-tag test uses four marks. In the matching argument take exactly $pC+1$ disjoint exceptional pairs if the claimed bound fails, discarding any excess **before** forming the combined row. That row has at most $1+2(pC+1)$ marks. For $`N\ge12`$ and $`4HF\le N`$ the budget $`12p(HF+2C)\le N-1`$ gives

```math
4\le N/2,\qquad 1+2(pC+1)\le N/2,\qquad N/2+(p+1)HF\le N .
```

Thus every use of the cap in that proof is justified. [Packing.lean](Packing.lean) checks this arithmetic, the disjoint addition of marks, the finite independent-set estimates and the matching cover. A row of exactly $N/2$ marks really is mixed, with $N/2$ baseline pairs and $`2(N/2+1)\binom{N/2}{4}`$ opposite pairs.

### Forcing all three lists at once

For any singleton world $B$ marking $i$, let $`Z_B`$ be a fixed choice of the exceptional set from the packing lemma, of size at most $pR$. Make these choices using the whole family of legal extensions, **before** sampling companions.

Sample an ordered triple of distinct indices uniformly. Given its three marks apply the coupling lemma, with $`B_i`$ for each singleton and $T$ for the common triple. Conditional on any one position having index $i$ and singleton view $`B_i=B`$ of positive probability, either specified companion is uniform among the $N-1$ other indices. This follows by multiplying each ordered triple probability by the same marginal probability $`\mu_i(B)`$ for that view. Thus

```math
\Pr[\text{some companion belongs to its anchor's exceptional set}]
\le \frac{6pR}{N-1}\le\frac12 .
```

No conditioning on the other views or the triple oracle is used. [Views.lean](Views.lean) checks this finite six-event escape implication, given the individual marginal bounds. Its equal-weight sample formalization applies because the construction is finite and rational, so one can repeat outcomes to clear denominators.

Choose an outcome avoiding all six events. By compatibility and the packing lemma, above each $`w_i`$ the passing signed list in $T$ equals that in its corresponding $`B_i`$. In $`B_i`$ no other word is genuine, so projection and normalization force this list to have weight one. In $T$ these three words are all the genuine words. Their total is three, contradicting the required one.

## One completed oracle

Enumerate every deterministic polynomially clocked verifier with its polynomial tag length bound infinitely often. At each stage take $n$ beyond all frozen lengths and sufficiently large for the preceding inequalities. If some legal extension has a projection or weight failure on the required one- or three-mark rows, freeze such an extension through $H$. Otherwise the finite contradiction supplies a legal mixed row with exactly $N/2$ marks and an anchor with more than $p$ passing tags. Freeze it through $H$. The clocks bound every query in every computation deciding these facts. Later stages cannot change membership, answers, choices or rejection at the relevant addresses.

The union is a total legal oracle. Any candidate correct on both required sizes must at every one of its stages have incurred the second outcome, hence more than $(N-1)/(12R)$ passing tags at those infinitely many arities. This defeats every polynomial bound in the printed input size. The same oracle serves the exact-three rule for **all** input circuits and verifiers, including those produced during other computations. Random choices were used solely for a finite existence proof at a stage.

A joint per-assignment rule for arbitrary oracle circuits would give the forbidden pair verifier by taking the circuit that checks an actual pair as its assignment, retaining and cancelling the old sign and then using the proposed rule. Its overhead is two passing tags. Thus the separation holds in both formulations. It excludes transformations that continue to work with a shared membership oracle. It leaves the ordinary printed-circuit implication open.
