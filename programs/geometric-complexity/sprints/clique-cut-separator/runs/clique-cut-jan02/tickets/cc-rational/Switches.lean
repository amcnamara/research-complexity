import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CliqueCut
open Finset

/-- Each signed reading is known up to the leaked mass. The endpoints
    have the same measured singleton probabilities in both realizations. -/
theorem switch (p q x y X Y s η : ℝ)
    (a : |p-x| ≤ η) (b : |q-y| ≤ η)
    (c : |p-X| ≤ η) (d : |q-Y| ≤ η)
    (plus : |s - (x-y)| ≤ η) (minus : |s - (Y-X)| ≤ η) :
    |p-q| ≤ 3*η := by
  simp only [abs_le] at *
  constructor <;> linarith

variable {I : Type*} [Fintype I]

/-- Remove pieces carrying too much contamination in any realization.
    The remaining clean mass on the chosen vertices forces one usable piece. -/
theorem retain (w x : I → ℝ) (ok : I → Prop) [DecidablePred ok]
    (prob : ∑ i, w i = 1) (nonneg : ∀ i, 0 ≤ w i)
    (small : ∑ i, (if ok i then 0 else w i) < 1/12)
    (mass : 5/12 ≤ ∑ i, w i * x i) (bound : ∀ i, x i ≤ 1) :
    ∃ i, ok i ∧ 0 < w i ∧ 1/3 ≤ x i := by
  by_contra bad
  have b : ∀ i, w i * x i ≤ w i * (1/3) + (if ok i then 0 else w i) := by
    intro i
    by_cases h : ok i
    · rw [if_pos h, add_zero]
      rcases (nonneg i).eq_or_lt with hz | hp
      · rw [← hz, zero_mul, zero_mul]
      exact mul_le_mul_of_nonneg_left
        (le_of_not_ge (fun e => bad ⟨i, h, hp, e⟩)) hp.le
    · rw [if_neg h]
      linarith [mul_le_mul_of_nonneg_left (bound i) (nonneg i), nonneg i]
  have t := sum_le_sum (s := (univ : Finset I)) (fun i _ => b i)
  rw [sum_add_distrib, ← sum_mul, prob] at t
  linarith

/-- A bound on variation between clean vertex weights controls the cost
    of replacing them by the mean weight for every nonnegative reading. -/
theorem replaceMean (x g : I → ℝ) (m δ R : ℝ) (δpos : 0 ≤ δ)
    (flat : ∀ i, |x i - m| ≤ δ)
    (cost : ∀ i, 0 ≤ g i ∧ g i ≤ R) :
    |(∑ i, x i * g i) - m * (∑ i, g i)| ≤ (Fintype.card I : ℝ) * (δ*R) := by
  rw [mul_sum, ← sum_sub_distrib]
  apply le_trans (abs_sum_le_sum_abs _ _)
  have b : ∀ i, |x i * g i - m * g i| ≤ δ*R := by
    intro i
    rw [← sub_mul, abs_mul, abs_of_nonneg (cost i).1]
    exact mul_le_mul (flat i) (cost i).2 (cost i).1 δpos
  have h := sum_le_sum (s := (univ : Finset I)) (fun i _ => b i)
  simpa only [sum_const, card_univ, nsmul_eq_mul] using h

#print axioms switch
#print axioms retain
#print axioms replaceMean
end CliqueCut
