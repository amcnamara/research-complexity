# Separate pointer bits can cut the optimal cost to its square root

**Candidate for the lift obligation.** The [earlier comparison](../ge-synth-simultaneous/pointers.md) at `5b51ce16f677e9a161030ff6f415a34bef327772` left a gap on the [three-block return](../../results/ge-synth-simultaneous.json) at `fe1ac792120cd31228ec90b12f009c594b36cc33`. The upper bound here attains the separate-bit lower bound on that same formula. Constant verification width permits a quadratic loss, starting at width three.

In the table each cost includes one plus the logarithm of **all** sites and the larger of the pointer depth and the single output-decoder depth. Use deterministic worst-case trees on one arbitrary Boolean assignment. Every legal output must report a violated clause. Both End-of-Line and End-of-Potential-Line have the bounds shown.

| Clause search | Separate bits | Whole values | Dependency |
| --- | --- | --- | --- |
| [Three original blocks](pyramid.md) with $`N=\Theta(n^3)`$ variables | $`\Theta(\sqrt n)`$ | $`\Theta(n)`$ | Prior integer mass bound for the lower sides |
| [Three literals and four occurrences on those blocks](pyramid.md#checking-the-new-local-failures) | $`\Theta(\sqrt n)`$ | $`\Theta(n)`$ | UNARY's separate mass bound for its own formula |
| [Any width at most two](width.md#general-upper-and-lower-tests), smallest unsatisfiable subformula of size $s$ | $`\Theta(1+\log s)`$ | $`\Theta(1+\log s)`$ | Decoder leaves and contradictory paths |
| [Width three with four occurrences](width.md#width-three-requires-the-full-loss), worst case with $M$ clauses | $`\Theta(\sqrt M)`$ | $`\Theta(M)`$ | Direct parity control, independent of both mass bounds |

For the first, second and fourth rows even the **full image** requirement leaves these optima unchanged. For width at most two, full image replaces $s$ by the number of clauses that can ever fail. For the two three-block versions, [equation (2)](pyramid.md#claim-and-dependence) gives the complete size tradeoff under ordinary decoding. In particular log size $`O(\sqrt n)`$ suffices at bit depth $`O(\sqrt n)`$ with zero decoder queries. The budget concerns local access, without a bound on traversal time.

## Which conversion fails

[Göös et al. v3, July 22, 2024, §3.1](https://arxiv.org/pdf/2205.02168v3#page=11) explicitly allow a logarithmic change for binary encoding. [Definition 4](https://arxiv.org/pdf/2205.02168v3#page=13) uses a tree per target bit and one tree producing an entire source answer per target answer. [Theorem 7](https://arxiv.org/pdf/2205.02168v3#page=21) and [Lemma 4](https://arxiv.org/pdf/2205.02168v3#page=22) use the depths of whole successor and predecessor functions in the conversion to unary Nullstellensatz. For the [layered problem](https://arxiv.org/pdf/2205.02168v3#page=12) we count mutual edges directly, without needing the reverse proof conversion in [Theorem 9](https://arxiv.org/pdf/2205.02168v3#page=28).

For $m$ sites and depth $d$ per bit, reading a value costs at most $`d\lceil\log_2(m+1)\rceil`$. Counting the encoded length instead of sites changes log size only by a constant factor. The [width-three tests](support.md) require linear degree and exponential distinct support separately, even with $`d,\log m=O(\sqrt M)`$. Hence the loss on reading a value is necessary in general for both numerical conclusions. The whole-value conversion and the polylogarithmic class statements remain intact. These tests do not separate ordinary computational classes.

## Transfer and receiving decision

My checkpoint of December 26 at 07:14 UTC recorded prior knowledge of the long clause and the three blocks. I expected a direct gate replacement to introduce troublesome new failures, but proposed encoding a boundary of local answers. I recorded batching and the first pyramid idea before receiving PARITY's prediction. At 07:16 UTC the supervisor relayed [that frozen prediction](../ge-parity-bit-cost/prediction.md) before disclosure. PARITY expected a possible gap for narrow predicates in general and a linear cost in the residual model due to the single decoder.

[Replay](replay.md) at `7084ac73d1edc0ddf54a95be3bba87b99f332867` stores proposed answers in a name. Each coordinate checks one earlier question on its stored prefix or supplies the next answer. Mutuality validates the entire prefix. The [pyramid](pyramid.md) at `a85a610753a405d95c44b3ddbdaeb0d4c2c9deab` uses batches along successively shorter rows. Its key saving is that a flagged batch can remain an interval for the next cut. This avoids locating one false vertex at each stage.

PARITY's [receiving decision](../ge-parity-bit-cost/transfer.md) at `2984c6e5743bd8a07497cc90fd4c4c5607741cb0` accepts the sufficient condition. Each later name must be able to recompute each earlier observation separately within its own budget, and a terminal decoder must produce a full answer using only its own view. A common free tag permits replay. Different free tags require a separate argument or charged access.

PARITY rejects a sublinear tagged cost. Its [candidate result](../ge-parity-bit-cost/README.md) at `b0c23c0647f0b655375db94357ebd4e0d1c4b2e6`, via the [decoder-cover estimate](../ge-parity-bit-cost/proof.md), forces $`k+r+\ell+1=\Omega(t)`$ for histories of $k$ bits reporting only at completed strings on $t$ sites, even allowing arbitrary pointer computation. Here $r$ counts whole row replies and $`\ell`$ counts additional full residuals in the decoder. Extra reporting labels count toward the cover. The [receiving reruns](../ge-parity-bit-cost/controls.md) keep the three-block lower bound conditional on its separate premise. This is a receiving test. The two arguments require separate review.

## Comparison and checks

* The [width result](width.md) at `ad22606d54e6ab33601a9e61b3446b3e5fbfcdf2` uses classical implications and parity degree. [The support comparison](support.md) at `a7701169422a51517213ff8074bac2f3ae26b8c5` gives a direct restriction and an application of known size–degree and complement-expansion results, with a shared cut premise. Credit the regularization to UNARY. Credit [de Rezende et al., Lemma 4.2](https://arxiv.org/pdf/2001.02144v1#page=13) for the reversible pebbling characterization used in the earlier three-block test.
* **Priority open.** Program and paper searches included decision tree reductions, black-box TFNP, pointer encoding, pebbling, parity degree, PCR and succinct identities. The November 10 S2AG CS slice returned the same 42 citing records and 67 references for the [preprint](https://arxiv.org/abs/2205.02168v3), [FOCS](https://doi.org/10.1109/FOCS54457.2022.00111) and [JACM](https://doi.org/10.1145/3663758) lookups. Numbering and encoding here follow v3. No identical wording across editions is assumed. The preprint and proceedings searches for de Rezende et al. returned 27 citing records each. The JACM and preprint lookups for Mikša and Nordström returned 23 S2AG citations, while the conference identifier was unresolved in that index. The [December complement lemma](https://arxiv.org/pdf/2612.37676v1#page=10) lacks resolved S2AG coverage here. July cross-links, arXiv metadata through December 25, paper and program vectors, lexical fallbacks and web checks leave gaps.
* **Reproduction.** The following checks replayed at the proof revision above. The scripts check 552 graph pairs and a missing-replay control, 106,408 pyramid runs, the sign and copy controls, 18,432 batch scans and 12,288 local substitutions. Five Lean declarations use only `propext`. The graph encoding, general bounds, cited premises and transfer accounting remain hand arguments.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-pointer-bits
for file in replay pyramid width support
do
  python3 -B "$d/$file.py" || exit 1
done
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Replay.lean")
```

**Next decision.** Review the size tradeoff and the two obstruction tests separately. For attribution, distinguish the [reported qualitative Signed versus Weighted Hitting separation](https://arxiv.org/pdf/2612.37676v1#page=13) from parameters achieved simultaneously on one formula. The numerical pointer comparison by itself establishes no priority for that proof separation.
