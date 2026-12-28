import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A scalar row is a signed sum of probabilities. The second existential
   event keeps the first witness and adds a distinct selected index. -/
namespace GapRows
open Finset

def vote (p : Prop) [Decidable p] : ℤ := if p then 1 else 0

theorem removeOverflow (event extra : Prop) [Decidable event] [Decidable extra] :
    vote event - vote (event ∧ extra) = vote (event ∧ ¬ extra) := by
  by_cases e : event <;> by_cases x : extra <;> simp [vote, e, x]

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

def rows (h : ι → ι → ℝ) (w : ι → ℝ) (t : ι) := ∑ i, h t i * w i

theorem inverse (h : ι → ι → ℝ) (w : ι → ℝ)
    (unit : ∀ t i, |h t i| = 1)
    (flip : ∀ i j, i ≠ j → ∃ f : Equiv.Perm ι,
      ∀ t, h (f t) i * h (f t) j = -(h t i * h t j)) (i : ι) :
    ∑ t, h t i * rows h w t = (Fintype.card ι : ℝ) * w i := by
  have ortho (j : ι) : ∑ t, h t i * h t j =
      if i = j then (Fintype.card ι : ℝ) else 0 := by
    split
    · rename_i eq
      subst j
      have sq (t : ι) : h t i * h t i = 1 := by
        rw [← sq, ← sq_abs, unit]
        norm_num
      simp [sq]
    · rename_i ne
      obtain ⟨f, hf⟩ := flip i j ne
      have eq := Equiv.sum_comp f (fun t ↦ h t i * h t j)
      simp only [hf, sum_neg_distrib] at eq
      linarith
  simp only [rows, mul_sum, ← mul_assoc]
  rw [sum_comm]
  simp_rw [← sum_mul, ortho]
  simp

theorem stable (h : ι → ι → ℝ) (w reported : ι → ℝ)
    (unit : ∀ t i, |h t i| = 1)
    (flip : ∀ i j, i ≠ j → ∃ f : Equiv.Perm ι,
      ∀ t, h (f t) i * h (f t) j = -(h t i * h t j)) (i : ι) :
    |(∑ t, h t i * reported t) - (Fintype.card ι : ℝ) * w i| ≤
      ∑ t, |reported t - rows h w t| := by
  rw [← inverse h w unit flip i, ← sum_sub_distrib]
  simp_rw [← mul_sub]
  apply (abs_sum_le_sum_abs _ _).trans
  simp [abs_mul, unit]

theorem atom (p v w a b err : ℝ) (hw : 0 ≤ w) (hv : |v| ≤ 1)
    (mass : |w - a| ≤ err) (weighted : |b - w * p| ≤ err)
    (fit : |a * v - b| ≤ err) : w * |v - p| ≤ 3 * err := by
  have small : |(w - a) * v| ≤ err := by
    rw [abs_mul]
    exact (mul_le_of_le_one_right (abs_nonneg _) hv).trans mass
  rw [← abs_of_nonneg hw, ← abs_mul]
  rw [show w * (v - p) = (w - a) * v + (a * v - b) + (b - w * p) by ring]
  exact (abs_add_le _ _).trans (by linarith [abs_add_le ((w - a)*v) (a*v - b)])

#print axioms removeOverflow
#print axioms inverse
#print axioms stable
#print axioms atom
end GapRows
