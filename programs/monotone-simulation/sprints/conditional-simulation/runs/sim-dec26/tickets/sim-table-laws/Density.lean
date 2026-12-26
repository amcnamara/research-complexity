import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TableLaws
open Finset

variable {α : Type} [DecidableEq α]

omit [DecidableEq α] in
theorem binomial (t : ℝ) (R : Finset α) :
    (1 + t) ^ R.card = ∑ D ∈ R.powerset, t ^ D.card := by
  simpa only [prod_const] using (prod_one_add (f := fun _ : α => t) R)

/-- The conditional second moment in (14), fixing the first residual.
    Use t = 1/b - 1 and u = 1/κ. No uniform edge sizes are needed. -/
theorem overlapBound (R : Finset α) (law : Finset (Finset α))
    (p : Finset α → ℝ) (t u : ℝ) (ht : 0 ≤ t)
    (spread : ∀ D ⊆ R, (∑ X ∈ law, if D ⊆ X then p X else 0) ≤ u ^ D.card) :
    (∑ X ∈ law, p X * (1 + t) ^ (R ∩ X).card) ≤ (1 + t*u) ^ R.card := by
  have expand : ∀ X : Finset α, p X * (1 + t) ^ (R ∩ X).card =
      ∑ D ∈ R.powerset, (if D ⊆ X then p X else 0) * t ^ D.card := by
    intro X
    have inter : (R ∩ X).powerset = R.powerset.filter (· ⊆ X) := by
      ext D
      simp only [mem_powerset, subset_inter_iff, mem_filter]
    rw [binomial, inter, mul_sum, sum_filter]
    apply sum_congr rfl
    intro D _
    split <;> simp
  simp_rw [expand]
  rw [sum_comm, binomial]
  apply sum_le_sum
  intro D h
  rw [← sum_mul, mul_pow, mul_comm (t ^ D.card)]
  exact mul_le_mul_of_nonneg_right (spread D (mem_powerset.mp h)) (pow_nonneg ht _)

/-- Chebyshev for the low likelihood event on one thin exposure. -/
theorem lowerTail {Ω : Type} (W : Finset Ω) (p z : Ω → ℝ)
    (hp : ∀ w ∈ W, 0 ≤ p w) (tot : ∑ w ∈ W, p w = 1)
    (mean : ∑ w ∈ W, p w * z w = 1)
    (second : ∑ w ∈ W, p w * (z w)^2 ≤ 16/15) :
    (∑ w ∈ W, if z w < 1/2 then p w else 0) ≤ 4/15 := by
  have atom : ∀ w ∈ W, (if z w < 1/2 then p w else 0) ≤
      4 * (p w * (z w)^2) - 8 * (p w * z w) + 4 * p w := by
    intro w hw
    split
    · rename_i h
      have hn : 0 ≤ (1 - 2 * z w) * (3 - 2 * z w) :=
        mul_nonneg (by linarith) (by linarith)
      nlinarith [mul_nonneg (hp w hw) hn]
    · nlinarith [mul_nonneg (hp w hw) (sq_nonneg (z w - 1))]
  have add := sum_le_sum atom
  simp only [sum_add_distrib, sum_sub_distrib, ← mul_sum, tot, mean] at add
  linarith

/-- On any mask containing one thin trial, density is reduced by at
    most the n-thinning factor per available position, as in (15).
    q is the inverse of the larger rate. -/
theorem enlarge (law : Finset (Finset α)) (p : Finset α → ℝ)
    (hp : ∀ X ∈ law, 0 ≤ p X) (W T : Finset α) (h : W ⊆ T)
    (m : ℕ) (size : ∀ X ∈ law, X.card ≤ m) (n q : ℝ) (hn : 1 ≤ n) (hq : 0 ≤ q) :
    (∑ X ∈ law, if X ⊆ W then p X * (n*q)^X.card else 0) ≤
      n^m * ∑ X ∈ law, if X ⊆ T then p X * q^X.card else 0 := by
  rw [mul_sum]
  apply sum_le_sum
  intro X hx
  by_cases hw : X ⊆ W
  · rw [if_pos hw, if_pos (hw.trans h), mul_pow, mul_left_comm (p X)]
    exact mul_le_mul_of_nonneg_right (pow_le_pow_right₀ hn (size X hx))
      (mul_nonneg (hp X hx) (pow_nonneg hq _))
  · rw [if_neg hw]
    apply mul_nonneg (pow_nonneg (by linarith) m)
    split
    · exact mul_nonneg (hp X hx) (pow_nonneg hq _)
    · exact le_rfl

#print axioms binomial
#print axioms overlapBound
#print axioms lowerTail
#print axioms enlarge
end TableLaws
