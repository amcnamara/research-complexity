import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace LetterRound
open Finset
variable {I : Type} [Fintype I] [DecidableEq I]

/-- The scale here is for a unit input price, independent of the weights. -/
theorem entry {a b u v Q : ℝ} (hq : 1 ≤ Q) (ha : |a| ≤ 1) (hb : |b| ≤ 1)
    (hu : |u-Q*a| ≤ 1/2) (hv : |v-Q*b| ≤ 1/2) :
    |u*v-Q^2*a*b| ≤ 2*Q := by
  have hp : 0 ≤ Q := by linarith
  have bound : |u| ≤ 1/2 + Q := by
    calc
      |u| = |(u-Q*a)+Q*a| := by ring_nf
      _ ≤ |u-Q*a| + |Q*a| := abs_add_le _ _
      _ ≤ 1/2 + Q := by
        rw [abs_mul, abs_of_nonneg hp]
        exact add_le_add hu (by nlinarith)
  rw [show u*v-Q^2*a*b = u*(v-Q*b)+(u-Q*a)*Q*b by ring]
  apply (abs_add_le _ _).trans
  rw [abs_mul, abs_mul, abs_mul, abs_of_nonneg hp]
  have h₁ := mul_le_mul bound hv (abs_nonneg _) (by positivity)
  have h₂ := mul_le_mul (mul_le_mul_of_nonneg_right hu hp) hb (abs_nonneg _)
    (by positivity)
  linarith

noncomputable def err (C U : I → I → ℝ) (Q : ℝ) (i j : I) : ℝ :=
  ∑ k, (U k i*U k j-Q^2*C k i*C k j)

noncomputable def rem (C U : I → I → ℝ) (Q : ℝ) (i j : I) : ℝ :=
  (if i = j then Q^2/16 else 0) - err C U Q i j

/-- Diagonal dominance after rounding the auxiliary rows. -/
theorem dominant (C U : I → I → ℝ) (Q : ℝ) (h : 1 ≤ Q)
    (scale : 64*(Fintype.card I : ℝ)^2 ≤ Q)
    (small : ∀ k i, |C k i| ≤ 1) (near : ∀ k i, |U k i-Q*C k i| ≤ 1/2) (i : I) :
    (∑ j ∈ univ.erase i, |rem C U Q i j|) ≤ rem C U Q i i := by
  have hp : 0 ≤ Q := by linarith
  have total : (∑ j, |err C U Q i j|) ≤ Q^2/16 := by
    calc
      _ ≤ ∑ _j : I, ∑ _k : I, 2*Q := by
        apply Finset.sum_le_sum
        intro j _
        unfold err
        apply (abs_sum_le_sum_abs _ _).trans
        exact Finset.sum_le_sum (fun k _ =>
          entry h (small k i) (small k j) (near k i) (near k j))
      _ ≤ Q^2/16 := by
        simp only [sum_const, card_univ, nsmul_eq_mul]
        nlinarith [mul_le_mul_of_nonneg_right scale hp, sq_nonneg Q]
  rw [← sum_erase_add _ _ (mem_univ i)] at total
  have off : (∑ j ∈ univ.erase i, |rem C U Q i j|) =
      ∑ j ∈ univ.erase i, |err C U Q i j| := by
    apply Finset.sum_congr rfl
    intro j hj
    simp [rem, (mem_erase.mp hj).1.symm]
  rw [off]
  simp only [rem, if_true]
  linarith [le_abs_self (err C U Q i i)]

/-- Scalar arithmetic used after the 1/32-net estimate. -/
theorem net (g : ℝ) (h : (1-1/32)^2 * g ≤ 3/4*(13/12)) : g < 7/8 := by
  linarith

theorem moment : (9/8 : ℝ)^3 / (3/2) = 243/256 ∧ (243/256 : ℝ)^16 < 1/2 := by
  norm_num

#print axioms entry
#print axioms dominant
#print axioms net
#print axioms moment
end LetterRound
