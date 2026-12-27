# Five simultaneous readings on almost every position

**Confirmed under `locality`.** The positions seen by at most four distinct readers number $`o(N)`$. In particular, the raw pin and reader counts satisfy $`W\ge(5-o(1))N`$ and $`Q\ge(5-o(1))L`$.

Take binary logs, $`N=2^n`$, $`s=n^2`$, integral $`B=\Theta(n^4\log n)`$ and $`L=N/B`$. The set $Y$ consists of the tables computable on their address using at most $s$ paid gates in the binary AND and OR, unary NOT and constant basis. Each gate costs one. Inputs, output designation and fanout are free. There are $`Q=O(L)`$ fixed simultaneous readers. Each returns one arbitrary bit on at most $B$ fixed raw positions, with arbitrary overlap, no preprocessing and no dependence on other answers. A free deterministic decoder sees just the answer vector and decides membership on every table.

With $`d_i`$ the number of distinct readers of position $i$, the two consequences follow **separately** from

```math
W\ge\sum_i d_i\ge 5(N-o(N)),\qquad BQ\ge\sum_i d_i .
```

This counts repeated pins in $W$ and also works when $B$ bounds distinct positions. The review gives no sufficiency claim at five, no bound on general sequential observations or ordinary circuit cost, and no class separation.

## Evidence and independence

I used the single default pin of `mag-oracle-simultaneous` at `80f3e8936850fe850b3062c1ad2e77e42356b42a`, following the [post-freeze authorization](https://github.com/amcnamara/research-complexity/blob/df99d369d8742e1928bf6c65b44beea76aac8b0d/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-112444-hour-08.md#L95). The automatic manifest covers the parent directory and result. I reviewed only the following two files, checking the SHA-256 digests against the pin.

| Evidence | SHA-256 |
|---|---|
| [five.md](https://github.com/amcnamara/research-complexity/blob/80f3e8936850fe850b3062c1ad2e77e42356b42a/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-simultaneous/five.md) | `4e27fa6beb322cdca145c28e8041dbca746c52db061e2622674c2a19c5782b28` |
| [four.md](https://github.com/amcnamara/research-complexity/blob/80f3e8936850fe850b3062c1ad2e77e42356b42a/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-simultaneous/four.md) | `bf7c51fb12499b59dfdc6a22450f8b22c6daa5f536826d77acc84f9f152765de` |

Here are the test and prior exposure frozen at 11:34:44 UTC on 2026-12-27.

> Stress the case of three high-girth parity incidences plus one arbitrary blocking test per site. Such a system may be injective on small sparse inputs and isolate zero, so neither fact alone gives a decision obstruction. Test if a positive background can force many independent collisions despite the blocking tests. In particular, try to classify sites by how many readers can miss a flip in compatible local contexts, and test whether sites with at most one miss allow a large class of identical outputs on a cube around a cheap positive input. Challenge any reduction from four to two readers on distinct witnesses that interfere, repeated reader pairs and arbitrary high-degree neighbors. Check the size budget, distinct counts and raw pin convention separately.

> I checked earlier questions in this run including image size, ordinary and hybrid costs, incidence, affine lists, the four-reading simultaneous result and the two-pass parity result. I know the sibling and exact-threshold extension for sparse injectivity, the parity restriction and erasure method, rainbow cycle arguments, and the remaining difficulty with three endpoints after a single erasure. I also developed a common cheap input and repeated-trials proof for degree three and a fixed-partner check for the two-pass result. I have seen the single-name four-pin reference and summaries about feedback. I have not seen the proof of the assigned five-reading assertion.

The dependency `four.md` is byte-identical to the one I had previously checked. My independence is limited accordingly. Before opening `five.md` I recorded an approach using an active subset of addresses, trials at different inputs, and affine subspaces through most inputs of an arbitrary reader. The flat argument also appears in the source. I give the distinct approach below, including its costs, after checking the pinned implication.

In both arguments put $`\Lambda=\log|Y|=O(n^2\log n)`$ by listing the gate types, predecessors and output. Suppose $`\epsilon N`$ positions have degree at most four on a subsequence for fixed $`\epsilon\gt0`$. Collapse repeats in a reader's support. Give each candidate four distinct readers by filling missing incidences in four rounds with fresh constant readers, batching up to $B$ positions per reader. This preserves equality of observations and adds at most $`4\lceil L\rceil`$ readers. Write $`q\le CL`$ for the padded count with fixed $`C\ge1`$, and $F$ for all answers. At a positive input any equal-answer class is wholly contained in $Y$. A collision between two positives alone is harmless.

## Audit of the pinned argument

### Grouping and the decision step in (7)

Groups report tuples of actual reader bits. They are disjoint as sets of readers. Their supports may overlap. The first grouping step assigns positions to pairs sharing at least $`\gamma B`$ retained positions. A group of at most four readers has support at most $`4B`$ and sees at most three other groups per retained position. Hence it has at most $`12/\gamma`$ such partners. A bounded number of matchings covers the pair graph, so one retains a positive fraction of assignments. Marking both groups and leaving the other incident groups unmarked costs at most a factor sixteen. After merging those matched pairs that retained assignments, a retained site meets precisely one fewer group. By induction every reader in each incident group actually lists that site. In particular grouping cannot inadvertently add a fifth reader at a retained site.

Pass to a subsequence at each positive-density reduction. There are at most two mergers before reaching two groups. If the process stops earlier, the fraction touching a pair of multiplicity at least $`B/j`$ tends to zero for every fixed integer $j$. Taking successively larger $j$ only when that fraction is at most $`1/j`$ removes $`o(N)`$ sites and gives maximum pair multiplicity $`o(B)`$. The remaining cases have four singleton groups or one pair and two singletons.

The total of group support sizes is at most $`qB`$. For three random omitted address bits the entropy calculation in `four.md` bounds the expected number of incidences having a sibling in the same support by $`3qB\log(4B)/n=o(N)`$. For a uniform point of a support, the conditional entropy of the omitted coordinates is the mean log fiber size, at least the fraction in nonsingleton fibers. In coordinate order, dropping conditioning on later retained coordinates bounds each summand by its ordinary chain-rule term, included with probability $`3/n`$. Discard these defects. Removing entire fibers containing a point of degree above $H$ costs at most $`8CN/H`$. Take a common half for the last omitted bit $v$ and require all incident groups marked and all sibling groups unmarked. These requirements are disjoint and cost a factor at most $`2^{4+7H}`$. Thus $`|S|\ge\alpha N`$ for some fixed $`\alpha\gt0`$. A site of $S$ has no sibling **in any support meeting** $S$. Avoidance within its own groups alone would not suffice.

For (7), let the cheap background $X$ use only the projection $x$ retaining $`n-3`$ coordinates and cost at most $`s/2`$. Suppose distinct sets $`P,P'\subseteq S`$ of size at most $`kn`$ give the same answers after toggling. The union of group supports touching their symmetric difference has size $`O_k(nB)`$. On that union prescribe $X$ XOR the indicator of projected points of $P$. Sibling avoidance ensures consistency, including at other positions in that union. Computing all chunk indicators for chunks of $`\lfloor\log n\rfloor`$ bits and combining them for those points costs $`O_k(n^2/\log n)=o(s)`$ by shared prefix conjunctions. One XOR costs at most four more gates and a selector costs a constant number. The fresh cylinder test below costs $`O(\log n)`$.

As in `four.md`, a pattern on $`O(\log n)`$ projected coordinates missed by that union gives a fresh cylinder of more than $`\Lambda`$ projected points. On it start with omitted input $y$, using the prescription elsewhere. The initial cost is below $s$. With the third omitted input $u$ as temporary storage, substitute $`y\gets y\lor u`$, multiply $u$ by successive literals and finish each term by substituting a paid one. A negative literal uses three substitutions composing to $`\neg(\neg u\lor x_i)=u\land\neg x_i`$. One shared gate at an input increases minimum size by at most one. The prescription off the cylinder stays fixed and $v$ stays unused. Arbitrary disjunctions on the cylinder give more than $`|Y|`$ endpoints by testing at $`y=0`$. A predecessor at the first crossing therefore has exact minimum size $s$.

Toggling $`P\triangle P'`$ in this predecessor introduces dependence on $v$, since all changes lie in one half. The opposite restriction still costs $s$ by free extension and constant propagation. It is nonconstant. In any circuit for the changed table at least one gate directly reading $v$ disappears under restriction. A raw output of $v$ could not give this restriction. All propagated constants can be eliminated at a nonconstant output even when constants cost one. Thus the changed table is negative. Every affected reader sees exactly the local comparison from the supposed collision, while unaffected readers see the same word. This proves (7) with uniform bounds for every fixed $k$.

With two groups per site a bipartite cut and the bounded number of ordered singleton response labels preserve $`\Omega(N)`$ edges. In the absence of parallel edges, peeling below degree three leaves a nonempty graph and a tree to depth $n$ would exceed $`2^n`$ vertices. An even cycle of length at most $`2n+2`$ gives a collision on the two alternations at zero. This leaves only the three- and four-group cases.

### Compatible erasures and the walk bound (8)–(10)

An erasure witness in (8) must avoid **all other groups of its site**. With that condition, assign distinct roles to the endpoint groups and erased readers, and a neutral role to every other group of a witness. A bounded number of consistent constraints per site costs only a constant fraction for fixed $R$. Fixing a common ordered singleton response label also costs a constant factor. Each red color is a singleton reader, hence occurs on at most $B$ edges. All colors refer to one role each.

On a simple even cycle with no cyclically nonadjacent repetition in a red role, a color can occur at most twice. A repeated color sees one singleton on each alternation, with equal labels. For a once-used color toggle its witness on both sides. Every other group of that witness is neutral, so the witness cannot change a comparison elsewhere. The left and right endpoints see matched singleton labels. There are at most $`2n(1+2R)`$ toggles on either side and the two sets differ. This violates (7). Parallel edges already qualify as a length-two cycle, so the remaining graph is simple.

I checked the dependence on global color size in (9). After peeling, minimum degree $`d=\Omega(B)`$ follows from $`\Omega(N)`$ edges on at most $`CL`$ vertices. Write $M$ for symmetric normalized adjacency, $`M_c`$ for one color in a fixed red role, $D$ for the degree matrix and $`P_c=D^{-1/2}M_cD^{1/2}`$, $`P=\sum_cP_c`$. Each entry of $P$ and $`P^2`$ is at most $`1/d`$ by simplicity and stochasticity. Also $`\sum_{i,j}(P_c)_{ij}\le2B/d`$. Thus $`P^2 P_c\mathbf1`$ is coordinatewise at most $`2B/d^2`$. Left multiplication by $`P_c`$ and summing bounds the row sums of $`\sum_cP_cP^2P_c`$ by the same constant. The row sums of $`\sum_cP_c^2`$ are at most one. The corresponding symmetric matrices are similar to these nonnegative matrices, giving the two spectral bounds in (9).

In the eigenbasis of $M$ with eigenvalues $`\mu_i`$, put $`z_{cij}=|(M_c)_{ij}|^2`$. Each fixed row index satisfies

```math
\sum_{c,j} z_{cij}|\mu_i\mu_j|
\le \left(\sum_{c,j} z_{cij}\right)^{1/2}
     \left(\sum_{c,j} z_{cij}\mu_j^2\right)^{1/2}
\le \sqrt{2B}/d .
```

The same holds at a fixed column by symmetry. For nonadjacent steps there is at least one intervening factor on either arc. Remove one absolute eigenvalue from each power and apply weighted AM–GM with the remaining exponents $`a-1,b-1`$ summing to $`2n-4`$. This gives (10), also when one remaining exponent is zero. For $`T_j=\sum_i|\mu_i|^j`$, the eigenvalue one gives $`T_{2n}\ge1`$, and Hölder with at most $`2^n`$ vertices gives $`T_{2n-h}\le2^{h/2}T_{2n}`$ for $`h=2,4`$. The fraction excluded for all nonadjacent repetitions in both roles is $`O(n^2/\sqrt B)=O(1/\sqrt{\log n})`$. Consecutive reversals including the cyclic join cost $`O(n/d)`$ since $`(M^2)_{ii}=(P^2)_{ii}\le 1/d`$. A shortest closed segment of a surviving walk is simple, has no backtrack and inherits the required adjacency condition. The contradiction proves (8) uniformly, since any sequence of counterexample backgrounds with a positive density of eligible sites would give the same argument.

### The common background and (11)–(13)

Fix $K$ constant and $`R=100K`$. The ideal experiment uses independent activation with $`K/B\le p\le2K/B`$ and independent fair labels on active projections, zero elsewhere. The cost-limited experiment hashes the address by a binary linear map to $`m=\lceil6\log B\rceil`$ bits and uses two independent random polynomials of degree below $`l=\lceil\log B\rceil`$ over the field of size $`2^m`$. The hash is injective on any specified $`u\le16B`$ projections except with probability $`O(B^2 2^{-m})`$, since a nonzero difference maps to zero with probability $`2^{-m}`$. Given injectivity, Vandermonde evaluation gives the ideal law on up to $l$ keys. The threshold grid spacing $`2^{-m}`$ is smaller than the allowed interval for $p$. Matrix products over the binary field use XORs of cost at most four each. Polynomial-basis field multiplication uses $`O(m^2)`$ ANDs and XORs for convolution and a fixed linear reduction. Thus the total $`O(nm+l m^2)`$ is below $`s/2`$ eventually, for each realization.

For a pattern with $`j\lt l`$ active keys, including their labels, the two consecutive Bonferroni bounds for excluding the other activations use at most $l$ keys at a time. They bracket both laws and differ by $`(p/2)^j\binom{u-j}{l-j}p^{l-j}`$. Summing uses $`\binom uj\binom{u-j}{l-j}=\binom ul\binom lj`$. Under either law the chance of at least $l$ activations is at most $`\binom ul p^l`$. For $`u\ge l`$ the resulting local total variation is bounded by

```math
O(B^2 2^{-m})+(2^l+2)(32eK/l)^l=o(1/B).
```

For fewer keys only the hash error is needed. The precision matters since summing an $`o(1)`$ error over $N$ sites could swamp the $L$ scale.

In particular $`E_i(X)`$ is local to the incident groups. The only occurrence of the projection of $i$ in their union is $i$ itself. Changing its value exchanges the two sides of each erasure test at $i$, leaving the existence of witnesses invariant. Thus the event is independent of activation of $i$ **in the ideal experiment**. Compare first the joint event, then the erasure event alone, with the actual law. The resulting estimate is

```math
\Pr_{\mathrm{actual}}[i\in A,\ E_i]\le
p\,\Pr_{\mathrm{actual}}[E_i]+o(1/B).
```

Here $A$ is the active subset of $S$. Sum and apply (8) to each actual background to get $`o(L)`$ in (11). This avoids an unjustified independence assumption for a table drawn from a cheap family.

The probability, conditional on activation in the ideal law, of another active site sharing two groups is at most $`6\,o(B)p=o(1)`$. In each incident group the mean number of other active sites is at most $`8K`$. The tail at $R$ is at most $`(8e/100)^{100K}`$ by the subset union bound. These are again local events. Four groups and $`p\le2K/B`$ give the coefficient $`8KL`$ in (12). The same comparison gives $`\mathbb E|A|\ge\alpha KL-o(L)`$.

Within a singleton group, testing all fillings of its active sites splits the output into parity on the always-toggling coordinates plus a function of the remaining set $`U_g`$. Any other coordinate has an invisible flip after changing at most $R$ other active sites in a nonoverloaded group. For a nonbad site none of those sites meets another of its groups. Thus such a flip certifies an erasure as defined. Two singleton erasures at four groups, or one at three groups, would be counted by (11). At three groups one residual set is already allowed for the two-bit group. In both cases **every nonbad site belongs to at most one residual set**.

For fixed dimension $`d_0`$ and fraction $`\eta`$, every function on a sufficiently large binary cube with at most four values has a constant affine $`d_0`$-flat through all but an $`\eta`$ fraction of points. Each color's exceptional set contains no such flat. A set of density $`\rho`$ retains density at least $`\rho^2/2`$ after intersection with a suitable translate outside the span constructed so far. The average density over all translations is $`\rho^2`$, and the excluded span has vanishing relative size at every one of the fixed number of steps. The new intersection is invariant under the enlarged span. This proves the claim starting at density $`\eta/4`$. The finite proof below also handles a rational reciprocal below that threshold.

Condition in the ideal law on a group's activations and its word outside the active sites in $S$. Sibling avoidance ensures independent uniform bits on those active sites under this conditioning. The residual set and function were determined before exposing these bits. The failure event for that group depends only on its own support. Hence the expected number of failures among residual sizes in $`[u_0,R]`$ is at most $`(\eta+o(1))q`$ under the actual law. Conditioning also on other groups' tests could invalidate this estimate.

Delete bad sites and whole residual sets touching them. Except at overloaded groups where every active site is already bad, this costs at most $`1+4R`$ sites per bad site. Delete also the small and failed residual sets at costs at most $`u_0q`$ and $R$ times the failure count. An intact residual set now consists only of nonbad positions. It cannot be partly lost through a deletion of a different residual set. With $`d_0=\lceil1000(C+1)/\alpha\rceil`$, $`\eta=\alpha/(10000(C+1))`$, then $`u_0\ge d_0`$, and lastly sufficiently large constant $K$, the failure term $`R\eta CL`$ costs at most $`\alpha KL/100`$. The overload term is exponentially small in $K$ up to polynomial factors, and $`u_0 CL`$ is fixed relative to $L$. This verifies (13) with at least $`\alpha KL/2`$ survivors on one actual background.

Take the product of flats through that word in the surviving disjoint residual sets, leaving all other surviving sites free. The dimension is at least $`\alpha d_0 L/200\gt q+\Lambda`$, since $`\Lambda=o(L)`$. Every residual function is fixed. Contributions to other groups are additive, so requiring the full answer at the positive base costs at most $q$ dimensions. The class exceeds $`|Y|`$, a contradiction. This completes the check of (6).

## A second check by local sampling and repeated trials

The frozen adverse case has three parity incidences and a fourth arbitrary test. A single missed flip still leaves three incidences, where short cycles need not exist. I use the following alternative to (7)–(12). It works on a fixed sparse mask of positions, then compares many trials on that mask. The case of one arbitrary test uses the flat property above. The other case uses ordinary bipartite cycles. The repeated-trial step adapts my [earlier three-incidence check](https://github.com/amcnamara/research-complexity/blob/ad872796d5326f4342799a958f11fdf74fab8d84/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-four/review.md#independent-test-by-combining-changes-at-one-positive-table). I supply the details for four incidences, including joint misses and the order of constants.

### A fixed mask and local uniformity

Take a large constant integer $D$ specified below. A random binary affine map of the full address to $`\lceil\log B\rceil`$ bits selects a mask $A$ by retaining outputs less than $D$. Independent fair coefficients including translations give pairwise independent retention of density between $`D/(2B)`$ and $`D/B`$. Conditional on retaining a candidate, each incident reader has at most $D$ other retained positions in expectation. Drop candidates touching readers with more than $`8D`$ active inputs. The conditional loss is at most one half. Fix a mask leaving a set $H$ of at least $`\xi DL`$ candidates, $`\xi=\epsilon/4`$. **Keep all of $A$ active**, including sites of arbitrarily high degree.

Let $Z$ be ideal independent fair bits on $A$ and zero elsewhere. For any constant $`K\ge1`$ there is a distribution of positive tables $y$ on this mask with the following property. For any event on $`u\le Kn`$ active sites the actual probability is at least half the ideal one, and at most the ideal one plus $`\binom u2/(8K^2n^2)`$. Use a fresh uniform binary affine map to $`j=\lceil\log(8K^2 n^2)\rceil`$ bits followed by an independent uniformly filled Boolean table, masking by $A$. For those sites, conditional on distinct keys the law is ideal, and the collision probability is at most the displayed error. The multiplicative lower estimate matters for exponentially rare events.

Both maps and the mask comparison use $`O_K(n\log n)`$ gates. For the table choose a power of two $P$ between $`(\log n)/2`$ and $`\log n`$ as the number of columns. Share prefix indicators for the rows and columns. Build all $`2^P`$ subset disjunctions of the column indicators by adding one element at a time with a paid empty disjunction. For each row conjoin its indicator with its chosen disjunction, then OR the results. Including the mask, the cost is $`O_K(n\log n+2^j/P+P+2^P)=o(s)`$. Thus every actual sample is positive.

### Two bounded incidence cases

For a second large constant $T$ chosen before $D$, call a pair frequent if it occurs at least $`2T`$ times on $H$. The following reduction gives a set $I$ of at least $`\beta dL`$ sites and disjoint groups of readers, each group seeing at most $`8d`$ sites of $I$.

1. If fewer than half the sites of $H$ touch a frequent pair, remove the sites touching one and greedily select sites so no two share a pair. Each chosen site costs at most $`12T`$ sites via its six pairs. Take $`d=D`$ and $`\beta=\xi/(24T)`$. Each site meets four singleton groups, and any two of those groups share only that site in $I$.
2. Otherwise, repeatedly choose a pair with at least $T$ remaining sites and save $T$ of them. Remove every site touching either reader of the chosen pair. Count for each reader its uses as one of the other two readers of saved sites. When this count reaches or passes $T$ at the end of a step, remove all remaining sites touching that reader. These counts never exceed $`2T`$. With $g$ pairs selected at most $`2g`$ readers reach the cap, so at most $`32Dg`$ sites were removed. At termination assign each still present site that originally met a frequent pair to one such pair. Each such pair has fewer than $T$ remaining sites and at least $T$ removed. The total assigned is at most six times the number removed by counting pair incidences. Thus at least $`|H|/14`$ sites were removed and $`g\ge\xi L/448`$.

   The chosen pairs are disjoint. Independently keep each with probability one half. Keep a saved site if its own pair is kept and its other two readers lie outside all kept pairs. This has probability at least one eighth, even if both others lie in one pair. Some choice leaves at least $`gT/8`$ sites. Merge the kept pairs. Take $`d=T`$ and $`\beta=\xi/4000`$. Each site now has one two-bit group and two singletons.

Below it suffices for $d$ to be a large constant depending on $`\beta,C`$. First choose $T$ for case 2, whose $`\beta`$ is independent of $T$. Then choose $D$ for case 1. Even in case 2 all groups meeting $I$ see at most $`16D`$ active inputs from the original mask. The bound $`8d`$ is used only for incidences on $I$.

### Few simultaneous misses

Write $`m=|I|`$. Given the ideal bits outside $I$, call an incident singleton weak at a site if its probability of missing a flip there is at least $`\kappa`$ under the still uniform bits on $I$. At four singleton groups call the site vulnerable if two or more are weak. At three groups call it vulnerable if at least one singleton is weak. Choose the constants below in terms of $`\beta,C`$ before making $d$ large.

First suppose the expected number of nonvulnerable sites is at least $`m/4`$. Give each such site one designated group, the two-bit group when present, otherwise the sole weak singleton if one exists, or a fixed incident singleton. All others at this site are strong, meaning their miss probabilities are below $`\kappa`$. Independently mark groups red or blue fairly and require the designated group red and the others blue. Keep each qualifying site independently at rate $`c/d`$. Drop every sample touching a group with more than $`J=\lceil 100c\rceil`$ samples, where $`c\ge1`$ is fixed later. Conditional on the outside word and marks, a sampled site sees at most $`8c`$ expected other samples in each group. The chance of deletion is at most $`32c/J\lt1/2`$. The remaining set $P$ has

```math
\mathbb E |P|\ge mc/(128d)\ge\beta c L/128 .
```

Choose a fixed integer dimension $`k\gt 200000(C+1)/\beta`$. Let $`u_0\ge k`$ suffice for the flat property with failure fraction one quarter. Choose $c$ so $`C u_0\le\beta c/256`$, then $`\kappa\gt0`$ so $`4J2^J\kappa\le1/4`$. Discard red blocks containing fewer than $`u_0`$ sites of $P$, losing at most $`q u_0`$ positions.

Condition on the outside word, marks and sampling, so $P$ is fixed before exposing the ideal bits in $I$. In a remaining red block, further fixing all bits in $I$ outside its selected positions gives the flat property through the current word with probability at least three quarters. Separately, for every selected site of this block at each incident blue group, test its flip after **every** subset of selected flips at that blue group. Translation preserves the uniform law on $I$. The probability any such test fails for the block is at most $`4J2^J\kappa`$. This second estimate uses the first conditioning only. The union bound gives probability at least one half that the block passes both tests.

These tests transfer to the actual cheap law with additive error $`o(1)`$ per site. In detail, whether a specified site survives in a passing red block is local. To identify its block, inspect its incident groups, their candidate sites and those sites' incident groups. Trimming uses the initial samples in neighboring groups, and classification uses just the outside values in a site's incident groups. The blue tests inspect the selected sites at neighboring blue groups, with the same single trimming step. This requires only a fixed number of steps from the starting site in the incidence graph on $I$ and its groups, of degrees at most four and $`8d`$. Each visited group reads at most $`16D`$ active sites, with no need to explore further from outside positions. For fixed marks and sampling coins the full neighborhood is fixed in advance, independent of the word. Hence the additive estimate applies on a bounded set of bits. Also $`m\le 8d q`$, so the sum of errors is $`o(L)`$.

Some actual positive base therefore has at least $`\beta cL/1024`$ selected sites in passing blocks. Red blocks on the selected sites are disjoint and each contains at most $J$ sites. Use one $k$-flat per passing block and leave all other bits fixed. The dimension is at least $`k\beta cL/(1024J)`$. Since $`J\le101c`$, this exceeds $`q+\Lambda`$. All blue readers act by parity plus a constant on the passing coordinates, since every flip at those sites was tested even in the larger selected cube. Every red answer is fixed. We get too many accepted tables.

This rules out the proposed combination of three parity readings and a fourth arbitrary test, even if that test isolates the zero word.

### Many simultaneous misses

Otherwise at least $`m/2`$ sites have probability at least one half of vulnerability over the outside word, by averaging. At four singletons choose a fixed pair of weak readers per such site that are simultaneously weak with probability at least $`1/12`$ over the outside word. These two readers share no site of $I$ other than the tested one. Conditional on that outside word their miss events are independent, since a Boolean flip comparison is invariant under changing the tested bit. At three groups choose one singleton weak with probability at least $`1/4`$. Thus in both cases the designated readers all miss at the ideal word with probability at least $`\tau=\kappa^2/12`$, taking $`\kappa\le1`$.

Take any remaining collection of at least $`m/4`$ of these sites. Draw $`r=512`$ independent ideal words and retain sites whose designated readers miss at every word. The expected retained fraction is at least $`\tau^r`$. With probability at least $`\tau^r/2`$ there are at least $`\tau^r m/8=\Omega(dL)`$ retained sites. All implicit lower constants in this step and the graph selection below can be taken independent of $d,n$ for fixed $`\beta,C`$.

Build a bipartite multigraph with sites as edges. Each vertex represents a disjoint group of readers. Each edge's readers belong to its two endpoints, except possibly private designated readers that miss the flip on all trials and see no other retained edge. Here is the construction.

* **Four singleton groups.** Color readers left or right with probability $`p=1/\sqrt{128d}`$ each and neutral otherwise, independently. Require the two nondesignated readers to cross and the two designated ones neutral. An edge qualifies with probability $`2p^2(1-2p)^2`$. Delete qualifying edges sharing a designated reader with another qualifying edge. Conditional on qualification, there are at most $`16d`$ competitors and each qualifies with conditional probability at most $`2p^2`$ because two sites share at most one reader. The loss is at most one quarter. Thus the expected number of surviving edges is $`\Omega(L)`$, while the expected number of colored vertices is at most $`2pCL`$. Some coloring has a positive edge count and ratio $`\Omega(1/p)`$, by taking the expectation of edges minus a sufficiently small constant times vertices divided by $p$. Neutrality and deletion make both designated readers private.
* **Three groups with frequent pairs.** In this paragraph count multiplicities on retained sites. If at least half the sites contain a pair of groups of multiplicity at least $`d^{1/3}`$, take a maximal matching of such pairs. Its endpoints cover those sites, each seeing at most $`8d`$, so it has $`\Omega(L)`$ pairs. Each accounts for at least $`d^{1/3}`$ sites. A site cannot contain two disjoint pairs. Choose matched pairs independently with probability one half and keep their sites when the third group lies outside the chosen pairs. Merge the chosen pairs into vertices of one side, leaving the third groups as individual vertices of the other side. At least one quarter of the counted sites survive in expectation. This gives $`\Omega(Ld^{1/3})`$ edges on at most $q$ vertices with no private readers needed.
* **Three groups with few frequent pairs.** Otherwise remove all sites touching such a pair. Of the remaining $`\Omega(dL)`$ sites, group each by its designated singleton $w$. There are $`\Omega(L)`$ choices of $w$ with at least $`d^{3/4}`$ sites, since the smaller classes contribute at most $`CLd^{3/4}`$ and each class has size at most $`8d`$. For each such $w$ the other two groups form edges of maximum degree below $`d^{1/3}`$ by the pair bound with $w$. A greedy matching gives at least $`d^{5/12}/2`$ disjoint pairs. Color groups left or right with probability $`p=d^{-1/6}`$ each and neutral otherwise. For each such $w$, the probability of being neutral with a crossing pair in its matching is at least $`(1-2p)(1-\exp(-p^2d^{5/12}))\gt1/2`$ eventually. Choose one crossing pair per eligible $w$. Again the expected edges are $`\Omega(L)`$ against at most $`2pCL`$ expected colored vertices. This gives ratio $`\Omega(d^{1/6})`$ with $w$ private.

Every edge in these constructions meets all the readers in each of its endpoint groups. Where a group was merged, the remaining third or auxiliary readers of selected sites were required to be outside those mergers. Thus an edge cannot secretly affect a different vertex.

### Fix the change and combine the alternatives

At each endpoint label an incident edge by the answers of all its readers, in fixed order, on the $r$ trial words with just that edge flipped. Independently choose one uniform possible bit string per vertex and retain edges matching both choices. The two endpoints together represent at most four readers, so a fraction at least $`2^{-4r}`$ survives in expectation. Some graph has ratio at least $`b d^{1/6}`$ for $`b\gt0`$ independent of $d,n$. Now choose $d$ large enough that this exceeds $`d^{1/8}`$ and $`d^{1/8}-1\ge d^{1/9}`$.

Peel below degree $`d^{1/8}`$ to obtain a nonempty graph. An even cycle has length at most $`\ell=\lfloor24n/\log d\rfloor`$. Indeed parallel edges suffice, and otherwise a tree to depth $`\lfloor\ell/2\rfloor`$ would exceed $`2^n\ge q`$ vertices for large $n$. Bipartiteness precludes same-level edges. The two alternating sets on that cycle give equal answers when flipped separately on each of the $r$ trial words. Endpoints see exactly one flip per side with equal labels, private readers miss their single flip, and other readers are untouched.

The ordered list of sites determines the comparison without recording any trial-dependent choices. Consecutive sites share at least one original group of the incidence case, giving at most $`32d`$ choices for the next site. For large $d$ there are at most

```math
N\ell(32d)^\ell\le 2^{51n}
```

lists, since $`\log(32d)\le2\log d`$. For a fixed list the probability of success on all trials is its single-trial probability raised to the power $r$. By the union bound one fixed list has single-trial probability at least

```math
\left(2^{-51n}\tau^r/2\right)^{1/r}\ge2^{-n/8}
```

for sufficiently large $n$. Translating the ideal input by the first alternating set preserves its law. Hence for the full nonempty cycle support $E$ we have $`\Pr[F(Z)=F(Z\oplus E)]\ge2^{-n/8}`$, writing $`\oplus`$ for toggling positions.

Remove from consideration every site sharing any incident group with $E$, at most $`32d\ell`$ sites. Repeat until fewer than $`m/4`$ eligible sites remain, always using the original ideal distribution. This gives $`\Omega_d(L/n)`$ changes with disjoint incident readers. Each equality event depends on at most $`4\ell\cdot16D`$ active bits, so take $`K=1536D`$ in the common distribution of positive inputs. The multiplicative comparison gives expected successes at least a constant times

```math
(L/n)2^{-n/8}=\frac{2^{7n/8}}{nB}\gg\Lambda.
```

At one positive table more than $`\Lambda`$ changes succeed. Every union succeeds since each reader meets at most one change. These unions are distinct, giving more accepted tables than exist. This finishes the independent test in the simultaneous-miss case and establishes the same claim.

## External comparisons and verification boundary

[Kim, Lee, Liu and Tran, Theorems 1.1 and 1.3 and Section 2](https://arxiv.org/pdf/2211.03291v1#page=1) give the related properly edge-colored cycle method cited in `four.md`. [Alon, Bucić, Sauermann, Zakharov and Zamir, Theorem 1.1](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.70044) also treats proper colorings. Here the graph in (9) can have many adjacent equal colors. It has a global color-size bound in each of two roles. The separate trace check above accounts for both roles and the short length needed for (7). Neither external theorem is assumed for that argument.

For the density premise compare [Furstenberg and Katznelson as stated in Geelen and Nelson, Theorem 1.1](https://arxiv.org/pdf/1210.4522v1#page=1). It gives large affine geometries in dense representable sets. In the binary setting, a dense set of vectors can be embedded by adjoining a leading one. Its rank grows with the ambient dimension and the relative density loses at most a factor two. The particular through-point conclusion here follows by applying the density argument to each color's exceptional set. I verified the required binary statement directly.

I compared the scoped and historical indexes and public search with the academic graph. I checked the affine paper under [arXiv:1210.4522](https://arxiv.org/abs/1210.4522) and [the journal DOI](https://doi.org/10.1016/j.jctb.2014.11.008). The graph comparisons use the preprint and journal searches already made during the four-reader and two-pass checks. Coverage includes the S2AG computer science slice of 2026-11-10 with citing years starting in 2020, the July 2026 Crossref to arXiv mapping and arXiv metadata updates through 2026-12-25. The historical vectors were stale, reference and citation coverage is partial, and I did not reconcile the journal text of the affine paper with the preprint. There is no novelty verdict.

### Lean replay

[Flat.lean](Flat.lean) treats an elementary abelian two-group using addition, with the exponent-two law explicit. A finite set containing zero and closed under addition there is a binary subspace. A size of $`2^r`$ gives dimension $r$.

* `FlatReview.denseFlat` constructs a translate of such a space in a set of reciprocal density at most $c$ if the ambient size exceeds `cutoff c 1 r`. The recursive cutoff ensures an outside direction exists at every doubling step, with reciprocal density at most $`2c^2`$ at the next step.
* `FlatReview.almostAll` bounds the number of points lacking a monochromatic flat through them by the ambient size times the number of colors divided by $c$. Take an integer $`c\ge4/\eta`$ for the pinned application.
* `FlatReview.fiberBound` proves the count for a space of changes, an encoding injective there and a decoder accepting the answer class at zero change. Its translation hypothesis holds for affine answers, since adding two directions with equal answers cancels their linear parts. It yields $`|H|\le 2^q |Y|`$ for a space $H$ and $q$ output bits.

Replay from the repository root with Lean 4.19.0 and the adjacent Mathlib build.

```sh
file="$PWD/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-five/Flat.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "$file")
```

The three axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The circuit costs and decision transfer, graph arguments, probability estimates, assembly of the common affine space and asymptotic substitutions remain hand proofs. I make no formal coverage claim about other parent files.

**Next decision.** Retain the five-reading necessity for fixed simultaneous readers. At five separate incidences, ruling out three simultaneous erasures still allows two nonlinear groups per site. Their affine subspaces can overlap on variables. A transfer would need a new argument producing a large common set under those overlapping constraints.
