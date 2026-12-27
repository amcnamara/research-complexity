import Choice

/-!
Compress each uninterrupted table read to a state transformation. A fixed
address and the list of these transformations determine the diagonal answer.
The number of intervals can depend on the public seed. Choice.lean is pinned
in the replay instructions in README.md.
-/

open Finset Real TableChoice
open scoped BigOperators

noncomputable section
namespace IntervalRead

/-- The initial and intermediate address stretches may see the entire
diagonal address. Each table stretch may see the entire table. -/
structure Run (I S : Type) where
  count : ℕ
  first : I → S
  block : Fin count → (I → Bool) → S → S
  after : Fin count → I → S → S
  output : S → Bool

variable {I S : Type}

def Run.read (a : Run I S) (v : I → Bool) (i : I) : Bool :=
  a.output ((List.finRange a.count).foldl
    (fun s j => a.after j i (a.block j v s)) (a.first i))

def Run.report (a : Run I S) (v : I → Bool) : Fin a.count → S → S :=
  fun j => a.block j v

def Run.replay (a : Run I S) (w : Fin a.count → S → S) (i : I) : Bool :=
  a.output ((List.finRange a.count).foldl
    (fun s j => a.after j i (w j s)) (a.first i))

theorem replay_read (a : Run I S) (v : I → Bool) (i : I) :
    a.replay (a.report v) i = a.read v i := rfl

variable [Fintype I] [DecidableEq I] [Fintype S] [DecidableEq S] [Nonempty S]

/-- Linear in the interval count and in the total bias. This holds even
for a single choice of order whose accuracy guarantee fails. -/
theorem fixed (a : Run I S) :
    6 * (∑ i, 𝔼 v, agree (v i) (a.read v i)) - (Fintype.card I : ℝ) ≤
      18 * a.count * Fintype.card S * log (Fintype.card S) := by
  let g := score a.report a.replay
  have e := energy a.report a.replay
  change (∑ i, g i ^ 2) ≤ 2 * log (Fintype.card (Fin a.count → S → S)) at e
  rw [Fintype.card_fun, Fintype.card_fun, Fintype.card_fin,
    Nat.cast_pow, Nat.cast_pow, log_pow, log_pow] at e
  have t : (∑ i, (6 * g i - 1)) ≤ 9 * ∑ i, g i ^ 2 := by
    rw [Finset.mul_sum]
    refine sum_le_sum fun i _ => ?_
    linarith only [sq_nonneg (3 * g i - 1)]
  rw [sum_sub_distrib, ← Finset.mul_sum, sum_const, card_univ, nsmul_eq_mul, mul_one] at t
  change 6 * (∑ i, g i) - (Fintype.card I : ℝ) ≤ _
  linarith only [t, e]

/-- Pointwise success at least two thirds on the diagonal suffices.
All weights are taken over the same seed set before choosing an input. -/
theorem mixture {R : Type} [Fintype R] (a : R → Run I S) (p : R → ℝ)
    (hp : ∀ r, 0 ≤ p r) (ht : ∑ r, p r = 1)
    (good : ∀ (v : I → Bool) (i : I),
      2 / 3 ≤ ∑ r, p r * (if v i = (a r).read v i then (1 : ℝ) else 0)) :
    (Fintype.card I : ℝ) ≤
      18 * (∑ r, p r * (a r).count) * Fintype.card S * log (Fintype.card S) := by
  have bias (i : I) (v : I → Bool) :
      (1 : ℝ) / 3 ≤ ∑ r, p r * agree (v i) ((a r).read v i) := by
    have eq (r : R) :
        p r * agree (v i) ((a r).read v i) =
        2 * (p r * (if v i = (a r).read v i then (1 : ℝ) else 0)) - p r := by
      unfold agree
      split <;> ring
    simp_rw [eq]
    rw [sum_sub_distrib, ← Finset.mul_sum, ht]
    linarith only [good v i]
  have atIndex (i : I) : (1 : ℝ) / 3 ≤
      ∑ r, p r * 𝔼 v, agree (v i) ((a r).read v i) := by
    have h := expect_le_expect (s := univ) (fun v _ => bias i v)
    rw [Fintype.expect_const, expect_sum_comm] at h
    simpa only [← Finset.mul_expect] using h
  have total := sum_le_sum (s := univ) (fun i _ => atIndex i)
  rw [sum_const, card_univ, nsmul_eq_mul, sum_comm] at total
  simp_rw [← Finset.mul_sum] at total
  have bound := sum_le_sum (s := univ)
    (fun r _ => mul_le_mul_of_nonneg_left (fixed (a r)) (hp r))
  simp_rw [mul_sub, mul_left_comm (p _) (6:ℝ), ← mul_assoc (p _) _ (log _),
    ← mul_assoc (p _) _ (Fintype.card S : ℝ), mul_left_comm (p _) (18:ℝ)] at bound
  rw [sum_sub_distrib, ← Finset.mul_sum, ← Finset.sum_mul, ht, one_mul,
    ← Finset.sum_mul, ← Finset.sum_mul, ← Finset.mul_sum] at bound
  linarith only [total, bound]

#print axioms replay_read
#print axioms fixed
#print axioms mixture
end IntervalRead
