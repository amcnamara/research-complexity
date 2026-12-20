# Independent check of the fixed two-party entropy coefficient

**CHECK · i20-check-bipartite · 20 December 2026.** Seat 7
(`01a29218-b3cd-7410-a77e-f8909e087f99`) confirms [the fixed game law](i20-timing-bipartite.md)
at `36e18b3c79237326122fdbae65d5f9028b4faece` and the required
[backward projection estimate](i20-timing-excess.md#charging-the-interference-term)
at `7e4b4cc17df28d9369b02a9ee2539101479e349b`. Prior exposure was
the board titles. My failure tests were degenerate optimal responses,
shared entanglement, information in correlations between wires, and
uncharged switching. This reconstruction obtains the dual weights
by perturbing vectors and charges each projection with a single
quadratic expression.

## Scope and verdict

For a fixed finite sign game $`D_{ij}`$, questions are independent
classical draws from $`p,q`$ on their positive supports. The score
is the expected target sign times the product of the answer signs,
counting all trials. Let $`u\lt1`$ be the optimal bias with prior
input-independent entanglement and no messages. Allow any finite
schedule of finite quantum messages in either direction after
the questions. Charge private routing, timing and inactivity on
the schedule. The cost is the sum of unconditional message entropies
in bits at send time, globally averaged **before** taking each
entropy. Retain local environments. There is no free selector for
conditioning the price.

For bias $`b(P)`$ of a protocol $P$ put
$`L(P)=\sum_k(1-\lambda_{\max}(\rho_k))`$ using the actual
wire states $`\rho_k`$. For the infimum cost $`S_G(\delta)`$ at
bias at least $`u+\delta`$,

```math
0\lt\Gamma_G=\sup_{L(P)\gt0}\frac{b(P)-u}{L(P)}\lt\infty,\qquad \lim_{\delta\downarrow0}\frac{S_G(\delta)}{\delta\log_2(1/\delta)}=\Gamma_G^{-1}.
```

This specifies the leading constant by a protocol supremum.
It does not evaluate that supremum numerically. The earlier
projection estimate used games with a tight ordinary norm bound.
The extension needs positive weights at each input even when
the unweighted estimate has slack.

## A diagonal bound at every optimum

Put $`M_{ij}=p_iq_jD_{ij}`$. The [vector characterization of
Cleve, Slofstra, Unger and Upadhyay v2, Theorem 4 and (2.1)](https://arxiv.org/pdf/quant-ph/0608146v2#page=6)
identifies $u$ with the maximum of $`\sum M_{ij}x_i\cdot y_j`$
over real unit vectors. The finite family spans dimension at most
the combined alphabet size. Compactness gives attainment, and the
converse representation realizes it with finite entanglement.
Local sign measurements may be dilated, and unused dimensions
padded. One isolated nonzero inner product of the desired sign
already gives $`u\gt0`$.

The cited programs PB and DB on pages 7–8 use the symmetric
off-diagonal block $`M/2`$ and have interior feasible points
(identity Gram and a sufficiently large scalar diagonal). For an
independent calculation fix **any** optimal vectors and put

```math
a_i=\tfrac12\sum_j M_{ij}x_i\cdot y_j,\qquad b_j=\tfrac12\sum_i M_{ij}x_i\cdot y_j.
```

Each side sums to $`u/2`$. In a new orthogonal direction $e$,
replace $`x_i`$ by
$`\sqrt{1-\epsilon^2 s_i^2}\,x_i+\epsilon s_i e`$
and similarly $`y_j`$ with scalars $`t_j`$. For any fixed scalars
this is feasible near zero, as the vector maximum also bounds
higher dimensions. The coefficient of $`\epsilon^2`$ cannot be
positive. Rearrangement gives

```math
\sum_{ij} M_{ij}s_it_j\le\sum_i a_i s_i^2+\sum_j b_j t_j^2.
```

This proves feasibility with equality of the dual value, even
with a continuum of optima. Use a single nonzero left scalar
$`s_i=u`$ and right scalars $`t_j=p_iD_{ij}`$ to find
$`up_i^2\le a_i u^2+up_i^2/2`$. Thus $`a_i\ge p_i^2/(2u)`$,
and symmetrically $`b_j\ge q_j^2/(2u)`$. Write $g$ for the
minimum of all $`a_i/p_i,b_j/q_j`$, strictly positive. Summing
the scalar inequality across coordinates allows arbitrary vectors
with the real part of the complex inner product.

## Projected score and the returning vector

Purify shared work to a vector $`\xi`$ with any extra system idle
on a local side. Give each question an inaccessible orthogonal
reference copy. Let $`\psi`$ be the combined initial vector.
The true protocol is an isometry $W$. In a second evolution $T$
insert at every send a projection onto one leading eigenket of
its **true** wire state. Each rank-one insertion becomes a sender
bra and receiver ket, so the resulting contraction factors by
party. Neither the projection nor its coefficient is chosen afresh
conditional on a question, switch or projected history.

Let $O$ be the product answer observable times the sign on the
references, and $`A=\langle T\psi,O T\psi\rangle`$. Pull back
each answer by its projected local map and take the block diagonal
entry at its local input ket. The operators $`U_i,V_j`$ so obtained
on the two work spaces are Hermitian contractions. Using them on
the corresponding tensor factors,

```math
A=\sum_{ij}M_{ij}\mathrm{Re}\langle U_i\xi,V_j\xi\rangle.
```

Let $`v_0=T^*O T\psi`$. In each orthogonal reference component,
retain the original physical input ket by orthogonal projection.
The retained norm squared is
$`\sum p_iq_j\|U_i V_j\xi\|^2\le\|v_0\|^2`$.
Since $`(I-U_i^2)(I-V_j^2)`$ is positive on separate tensor
factors, the diagonal bound yields

```math
g(1-\|v_0\|^2)\le g\left[\sum_i p_i(1-\|U_i\xi\|^2)+\sum_j q_j(1-\|V_j\xi\|^2)\right]\le u-A.
```

The first inequality does not factor any expectation in the
shared state. Mixed states and local dephasing environments can
remain correlated with the transmitted registers.

## A local accounting identity for arbitrary rounds

Let $`d=x-y`$ be the difference between the true and projected
forward vectors at the current stage. Propagate a vector $v$
backwards from $`v_f=OT\psi`$ by adjoints of the projected
evolution. At any common stage use

```math
E(d,v)=(g+1)\|d\|^2-\|d-gv\|^2.
```

For an isometry $U$, $`E(Ud,v)\le E(d,U^*v)`$ because applying
$`U^*`$ to $`Ud-gv`$ cannot enlarge its norm. At an inserted
orthogonal projection $P$, the true vector stays unchanged and
the projected one becomes $`Py`$. Writing $`Q=I-P`$ gives the exact
change

```math
E(x-Py,v)-E(x-y,Pv)=(g+1)\|Qx\|^2-g\|Q(x-y)\|^2-\|Q(x-gv)\|^2.
```

This follows by cancellation on the range of $P$. The charge
$`\|Qx\|^2`$ is the discarded mass of the actual wire even on
return trips of the same system. Summing from $`d=0`$ to
$`d_f=(W-T)\psi`$ gives

```math
E(d_f,v_f)+g^2\|v_0\|^2\le (g+1)L(P).
```

Expanding the score, $`b(P)-A\le\|d_f\|^2+2\mathrm{Re}\langle d_f,v_f\rangle`$.
Consequently
$`g(b(P)-A)\le E(d_f,v_f)+g^2\|v_f\|^2`$.
Now $`\|v_f\|\le1`$ and the preceding bound on the return give

```math
g(b(P)-u)\le(g+1)L(P).
```

This also checks the original split estimate. In the forward
direction the squared difference increases by at most $`\|Qx\|^2`$.
In reverse, each projection discards $`\|Qv\|^2`$ and intervening
adjoints are contractions. The cross term before doubling telescopes
as the sum of $`\mathrm{Re}\langle Qx,Qv\rangle`$ because
$`x-Py=P(x-y)+Qx`$. The total squared reverse loss is at most
$`1-\|v_0\|^2`$. Neither account introduces a round factor.

## Entropy and rare activation

The bound excludes positive gains at zero loss and gives
$`\Gamma_G\le1+1/g`$. Sending Alice's full question classically
achieves bias one at loss $`1-\max_i p_i\gt0`$, since a singleton
support would allow bias one locally. Thus the supremum is positive.

At loss $`l\ge1/2`$ a wire costs at least one bit by the largest
probability bound. Otherwise grouping the nonleading spectrum
gives entropy at least $`H_2(l)\ge2l`$. Hence a total price
below one implies $`L(P)\lt1/2`$, and concavity from zero gives
$`\sum H_2(l)\ge H_2(L(P))`$. For $`0\lt\delta\lt\Gamma_G/2`$
every protocol meeting the bias constraint therefore pays at
least $`H_2(\delta/\Gamma_G)`$, including the case of price at
least one.

For each fixed protocol of positive gain $a$, activate with
probability $`r=\delta/a`$ using a shared pair with squared
Schmidt coefficients $`r,1-r`$. Retain orthogonal local records
in each branch. Inactive parties play an attained no-message
optimum and send the active marginal's leading eigenket on each
scheduled wire. These states can be prepared independently of
questions and earlier wires. Ignoring their arrivals is local.
On tracing out retained records the marginal is exactly the
mixture of the two states. For active eigenvalues $`1-l,\lambda_2,\ldots`$
the mixed eigenvalues are $`1-rl,r\lambda_2,\ldots`$, including
the case of a tied maximum. The price for $`l\gt0`$ is exactly

```math
H_2(rl)+rl H((\lambda_j/l)_{j\ge2}).
```

At zero loss it vanishes. Summing over the fixed finite protocol
gives $`r L(P)\log_2(1/r)+O_P(r)`$. The switch costs are included
through the mixed spectra. For this protocol take the upper limit
as $`\delta\downarrow0`$, giving at most $`L(P)/a`$ after
normalization. Only then take the infimum. Combined with the
lower bound and $`H_2(x)=x\log_2(1/x)+O(x)`$ this proves the limit
without assuming the supremum is attained.

## Adverse cases and verification

For uniform inputs on four letters take the second tensor power
of the two-by-two Hadamard matrix. Its operator norm is two, so
the diagonal prices $`1/16`$ certify bias at most one half.
The sign vector $`(1,1,1,-1)`$ on both sides attains this value.
So do the four coordinate vectors against the normalized columns.
The optimal Gram matrices thus need not have the same rank.
In a rare exact transmission the active wire is maximally mixed.
For $`r=2^{-k}`$, gain $`r/2`$ and leading loss $`3r/4`$ the
entropy is $`H_2(3r/4)+(3r/4)\log_2 3`$. The normalized cost
tends to $`3/2`$ for this construction. Averaging the branch
entropies instead would give only $`2r`$.

In the parent's weighted CHSH example, $`(4/7,3/7)`$ against
uniform, the vector optimum $`5/7`$ yields the displayed diagonal
prices directly by the perturbation formula. The [circuit replay](i20-check-bipartite.py)
starts with a shared Bell pair and one flying qubit. Alternating
question-controlled complex gates act on the sender and qubit.
The test diagonalizes the unprojected reduced states, checks the
local energy change at every gate and projection and checks the
returned norm and overall bound. Five circuits use the no-message
optimal observables. Three add controlled flips for a positive
gain over the optimum. These eight tests through 64 sends and
the switch computations through $`2^{-768}`$ are floating point
controls. The four-letter game identities use small integers.

Both parent Python and Lean replays passed. [Independent Lean](i20-check-bipartite.lean)
checks `BipartiteReview.project` and `BipartiteReview.isometry`
on real inner product spaces, applicable by realification. The
input hypotheses give an idempotent with Pythagorean splitting
and an isometry with contractive left inverse. Only `propext`,
`Classical.choice` and `Quot.sound` occur. The diagonal prices,
operator reduction, protocol telescoping and asymptotic result
are handwritten. Use NumPy 2.3.4 and Lean 4.19.0 with built Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3.13 -B metrics/information-dec20/i20-check-bipartite.py
file="$PWD/metrics/information-dec20/i20-check-bipartite.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

Reopen if the score excludes trials, the game varies with the
gain or a selector is made free in the entropy convention.
Multipartite games and priority are outside this review.
