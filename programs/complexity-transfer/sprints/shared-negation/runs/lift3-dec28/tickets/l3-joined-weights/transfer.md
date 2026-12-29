# From the joined weights to both complete closures

**WINDOW · circuit · candidate.** Apply the [new positive test](supplier.md) in the [middle-mask reduction](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement). This note checks the conversion as a user of that argument. No independent review is claimed. In particular we give a second, shorter route through the same grids that does not need the global matrix regularization.

## One raw decision

Use the [fixed Lift2 comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#one-fixed-comparison). At every sufficiently large order $v$ take its labelled ordered four-regular graph, split link trees, requests, matching, fillers and constants, and the first-core-vertex singleton charge $c$. Fix these before choosing any circuit. Write
```math
 n=P=16v,\quad \ell=\log_2 P,\quad L=\log_2\ell,\quad
 16\le g\le\ell,\quad h=g,\quad M=16n,\quad D=1+\lfloor n/g\rfloor.
```
The full positive closure $U$ consists of supersets of coherent edge-address rows. The full negative closure $V$ consists of subsets of the column words defined by common two-entry edge tables and the given local parities. Use deterministic nonuniform circuits with zero error on the promise. Count binary AND, binary OR and unary NOT once per physical gate, including complements of inputs. Inputs, constants, wires, depth, fan-out and reuse are free.

Use the [binary port columns](https://github.com/amcnamara/research-complexity/blob/f710864360bdd4f45e268026587e9a4e263757d2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-interfaces/columns.md#the-forced-vector). For address $z$ at vertex $i$ set
```math
             A_{i,z}=c_i e_*+\sum_{e\ni i}e_{e,z_e},\qquad \tau=e_*.
```
In a coherent row the two copies of each edge-coordinate cancel and the charge sums to one. Thus $\tau$ lies in the span of enabled columns on **all** $U$. Given a covering column, use its two table entries as the functional on each edge and set the functional to one at the star coordinate. Every enabled column evaluates to zero by the local parity condition, and the target to one. This holds on **all** $V$. The circuit below actually decides port span on the full cube. In particular it handles all words of the regional disagreement. No regional-pair flags need to be computed.

## Group the weights and share the padding

Let $x$ be total input weight and $`R=\mathrm{rank}(A)`$. Use $`A_*=\mathrm{diag}(A,I_n)`$ and target $`(\tau,0)`$. Enable the original input columns and the first $`p=n-g\lfloor x/g\rfloor`$ identity columns. Call this mask $S$. Its weight $`y=x+p`$ is in $`[n,n+g)`$, the complementary weight in $`[n-g+1,n+1)`$, and every identity coefficient is forced to zero in a solution.

If $r$ is the enabled rank, the kernel vectors supported on $S$ form a space $`V_0`$ of dimension $`d=y-r`$. The row vectors of $`A_*`$ supported on the complementary positions form a space $`V_1`$ of dimension $`d'=R+n-r`$, since the full row space projects onto the row space on $S$. The padding contributes to both counts. None of these quantities is an input to the circuit.

Take $`q=0,g,2g,\ldots,\lfloor n/g\rfloor g`$ as a grid of guesses for this argument, independently of the notation for hash lengths in the supplier. Write $`T_q=R+q+2g`$.

## Two sorts of positive calls

We first specify calls on either of the padded intervals, requiring correctness when their own enabled nullity is in $`[0,6g]`$. The [next step](#use-the-exact-central-promise) converts these to (1).

**Complementary calls.** Use a fixed matrix on $`2n`$ columns whose kernel is the full row space of $`A_*`$, such as a basis of its orthogonal complement. Append $j$ independent fair rows with right side $`e_1`$ therein, and zero right side on the fixed matrix. The mask is the complement of $S$. This asks for a member of $`V_1`$ hitting that one right side. Use the distinct values $`j=T_q\le2n`$, taking a majority of trials separately at each value. Define the guard at $q$ to be the complement of the suffix OR of these answers for $`j\ge T_q`$. An empty suffix gives guard one. We implement the guard by duality below.

For a fixed space of dimension $u$, $j$ random rows restrict to a uniform matrix there. Failure of injectivity has probability at most $`2^{u-j}`$, by union over nonzero inputs. Failure of surjectivity has probability at most $`2^{j-u}`$, by union over nonzero output functionals.

* When $`d'\le T_q-g`$, every tested $`j\ge T_q`$ has injectivity except with probability at most $`2^{-g}`$, and the probability of any hit is at most $`2^{d'-j}\le2^{-g}`$ by the nonzero target. Thus per index except for these two events, the call has zero nullity and must answer no. This makes the guard pass after successful amplification.
* When $`d'\ge T_q+g`$, there is a last grid point $`j\le d'-g`$ at least $`T_q`$, with $`g\le d'-j\lt2g`$. The grid of guesses runs far enough because $`d'\le R+n`$ and $`d'\le2n`$. Surjectivity fails with probability at most $`2^{-g}`$. Otherwise a hit exists with the required nullity, making the guard fail after amplification.

**Target calls.** At $q$ append $`l=\max(0,q-g)`$ independent fair rows to $`A_*`$, with zero target on these rows. Use $S$.

* On a feasible input take $`q=g\lfloor\max(0,n-r)/g\rfloor`$. Then $`d'\le T_q-g`$ and $`q\le d\lt q+2g`$. The guard passes. Either $`l=0`$ or $`d-l\ge g`$. Thus except with probability at most $`2^{-g}`$ the map on $`V_0`$ is onto. Adjust any original solution by a kernel vector to make the appended values zero. The remaining nullity is $`d-l\lt3g`$.
* On an infeasible input any potentially passing guard has $`d'\lt T_q+g`$. Thus $`n-r\lt q+3g`$, $`d\lt q+4g`$ and $`d-l\lt5g`$. The expected number of surviving homogeneous vectors is $`1+(2^d-1)2^{-l}`$. Markov bounds the probability of nullity above $`6g`$ by $`2^{1-g}`$. Infeasibility persists under adding rows. This deals also with every guess inside the indeterminate guard range.

All statements about a guard here are conditional on correct majorities at the required indices. No conclusion is used at an index for which neither type of guarantee applies.

## Use the exact central promise

Here are the regularization details for [the prescribed version](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#put-every-test-in-the-same-middle-interval). Each first-stage call has $`2n`$ columns, nonzero target, and weight in $`[a,a+g)`$ with $a$ equal to $n$ or $`n-g+1`$. Append $g$ enabled zero columns. Add $`K=M-a-g`$ independent enabled unit columns in a new direct summand of dimension $K$. Give independent uniform coordinates in that summand to all old columns, the $g$ columns with zero old part and the target. The units can make up any difference, so the answer is unchanged. Rank increases by $K$, nullity by $g$ and the weight goes to $`[M,M+g)`$.

Map uniformly linearly to $`m=M+2g`$ rows. For a fixed mask the prior enabled span together with the target has dimension at most $`M+g`$. Failure of injectivity there has probability at most $`2^{-g}`$. Otherwise the answer and the enabled rank survive. Append $`F=2M-2n-g-K`$ disabled independent uniform columns. Before use discard trials failing the three global conditions of (1), substituting a constant circuit. This is a choice in the wiring, made without reference to the mask.

For clarity, the probability of such a discard is small **uniformly over the first-stage system**. The projection is injective on the units except with probability $`2^{K-m}`$ at most. Conditional on the projection and this event of injectivity, make those columns the first $K$ coordinate vectors. The top parts of all other columns including the target are independent uniform vectors, by the independent top additions, and the disabled columns are uniform on all rows.

1. A fixed nonempty short dependence that uses a nonunit has probability at most $`2^{-K}`$ by the top coordinates. The units have no dependence. The number of supports of size at most $`M/32`$ among $`2M+1`$ columns is below $`2^{M/3}`$ eventually by the binomial volume bound.
2. To exclude a short nonzero row combination, test its values on the units and the $F$ disabled columns. For each prescribed unit pattern there are at most $`2^{m-K}`$ choices. For each nonzero one, a specified pattern on the disabled columns costs $`2^{-F}`$. The number of joint short patterns is at most the same ball volume. Since $`m-K-F=-M+2n+3g`$, the union bound is exponentially small. This also excludes any nonzero combination giving the zero word, proving full row rank.
3. Given a subset with $u$ units and $v$ other columns, quotient by those units and keep the remaining top rows. The resulting $`(K-u)\times v`$ rectangle is uniform. Use the [rank estimate](supplier.md#simultaneous-guarantees-and-deterministic-wiring) with $`b_0=\lceil3\sqrt M\rceil`$. The chance of any lower rank than $`\min(K,u+v)-b_0`$ in the original subset, over all subsets, is at most $`4\cdot 2^{2M+1-b_0^2}`$. Since $`m-K=a+3g\le n+3g`$, this gives the required third bound.

Combining errors, any required first-stage answer receives the correct sign with the correct central promise except with probability at most $`8\cdot2^{-g}`$. A fixed good matrix has the [deterministic supplier](supplier.md) on **all** masks with the central promise. There is no new probabilistic cost for using it.

**Direct check without global regularization.** The supplier proof also applies to each of the first-stage systems as it stands. Use its own interval start $a$ and $`2n`$ real columns, $`A=a+g-1`$ randomized rows, and the old height in the original final check. This height is $`O(n)`$ because one can take a row basis for the fixed equations and every append has at most $`2n`$ rows. The rank proof needs just nullity at most $`7g`$. The $`6g`$ bound suffices. The same size estimate with $n$ as scale follows. Thus the conclusion does not hinge on imposing or recognizing any global regularity. The preceding calculation checks the requested reduction with all three conditions retained.

## Amplify, dualize and select once

For each index use the least odd number $N$ at least $`16n/g`$ independent first-stage trials including the conversions. For each fixed word and required answer the probability of an erroneous majority is at most
```math
              2^N(8\cdot2^{-g})^{N/2}\le 2^{-Ng/4}\le2^{-4n}.
```
This uses $`g\ge16`$. Union over all $`2^n`$ raw words and $`O(D)`$ indices leaves fixed constants working throughout. For every guess AND the guard with its target majority, then OR over guesses. Feasibility has a winning guess. On infeasibility every guess is blocked by one of the two preceding tests.

Compute the complementary majorities and suffix ORs by **dualizing that entire positive circuit**, interchanging AND with OR and swapping constants. Feed the ordinary mask $S$ rather than its complement. This computes all guards at the same cost without any input complements. Padding constants **internal** to the complementary circuits are exchanged as well.

Count all physical gates. With supplier price $s$ there are $`O(D^2)`$ calls including their repetitions. Majority by triangular positive threshold tables costs $`O(D^3)`$ in total. Shared suffix gates and the final ANDs and ORs cost $`O(D)`$. Compute all raw thresholds in $`O(n^2)`$. The sole selector binary-searches $`\lfloor x/g\rfloor`$ on a padded tree of $D$ possible indices. At each depth OR the midpoint tests ANDed with their parent flags. There is one live parent. Use a single NOT on the resulting bit to route both children at all parents with appropriate ANDs. The tree costs $`O(D)`$ gates and at most $`\lceil\log_2 D\rceil`$ NOTs. Its one live leaf sets the identity permissions by prefix ORs shared through the entire circuit. No guessed layer in any supplier costs a selector.

We obtain, exactly in the units of (2),
```math
 \begin{aligned}
  \text{NOTs}&\le\lceil\log_2(1+\lfloor P/g\rfloor)\rceil
       =\ell-\log_2 g+O(1),\\[0pt]
  \text{size}&=O(D^2(s+1)+D^3+P^2)\\[0pt]
       &\le P^7\,2^{37g+O(\sqrt{\log_2 P})}/g^2+O(P^3).
 \end{aligned}
```

For $`g=\lfloor\ell/128\rfloor`$ this is $`O(P^{15/2}/g^2+P^3)=o(P^8)`$ at every sufficiently large order, giving $`K_8(P)\le\ell-L+O(1)`$. At $`g=\lfloor\sqrt{\ell}\rfloor`$ the NOT count is $`\ell-L/2+O(1)`$ and the price is $`P^{7+o(1)}`$. A slower diverging width costs the same exponent and saves $`\log_2 g-O(1)`$. For **each fixed exponent** $`a\gt7`$ take $`g=\lfloor c\ell\rfloor`$ with $`0\lt c\le1`$ and $`37c\lt a-7`$. This gives the matching endpoint at that fixed exponent on all sufficiently large orders. No degree increases along a sequence of requested savings.

With the [original lower comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing), this implies $`K_a(P)=\ell-L+O_a(1)`$ for every such fixed $a$, conditional on the stated induced packing, fixed-alphabet Index lifting at $`2^{32784}`$ and connected rational Tseitin degree premises. The circuit construction itself uses none of the two proof-complexity inputs. It is a candidate improvement of the upper endpoint. In this model it would rule out a universal lower midpoint or a constant loss lower bound at eight. It has no implication here that a complexity class separates.
