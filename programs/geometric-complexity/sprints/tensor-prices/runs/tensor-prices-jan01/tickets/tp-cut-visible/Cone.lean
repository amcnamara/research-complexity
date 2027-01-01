import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace VisibleCone
open Finset

variable {I : Type} [Fintype I]

-- At a common zero every participating column is on the exposed face.
theorem restrictFace (c gap : I → ℝ) (hc : ∀ i, 0 ≤ c i)
    (hg : ∀ i, 0 ≤ gap i) (hzero : ∑ i, c i * gap i = 0) :
    ∀ i, c i ≠ 0 → gap i = 0 := by
  intro i hi
  have h := (sum_eq_zero_iff_of_nonneg
    (fun j _ => mul_nonneg (hc j) (hg j))).mp hzero i (mem_univ _)
  exact (mul_eq_zero.mp h).resolve_left hi

-- beta is the length in the one visible coordinate. Move to a row
-- of positive price p for this coordinate where the upper endpoint wins.
theorem excess (c d : I → ℝ) (β p : ℝ) (hβ : 0 ≤ β) (hp : 0 < p)
    (hc : ∀ i, 0 ≤ c i) (hd : ∀ i, d i ≤ β)
    (exactAt : ∑ i, c i * (d i * p) = (β+1)*p) :
    (∑ i, c i * d i) = β+1 ∧ 1 < ∑ i, c i := by
  have coeff : (∑ i, c i * d i) = β+1 := by
    apply mul_right_cancel₀ hp.ne'
    simpa only [sum_mul, mul_assoc] using exactAt
  refine ⟨coeff, ?_⟩
  by_contra! h
  have impossible : β+1 ≤ 1 * β := by
    calc
      _ = ∑ i, c i * d i := coeff.symm
      _ ≤ ∑ i, c i * β := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hd i) (hc i)
      _ = (∑ i, c i) * β := (sum_mul univ c β).symm
      _ ≤ _ := mul_le_mul_of_nonneg_right h hβ
  linarith

-- Reuse the column on any row. T is the upper endpoint deficit
-- and t is this row's coordinate price.
theorem universal (c d : I → ℝ) (β t T : ℝ) (hT : 0 ≤ T)
    (coeff : (∑ i, c i * d i) = β+1) (heavy : 1 < ∑ i, c i)
    (dom : ∑ i, c i * (T + d i * t) ≤ T + (β+1)*t) :
    T = 0 := by
  have identity :
      (∑ i, c i * (T + d i * t)) = (∑ i, c i)*T + (β+1)*t := by
    rw [← coeff, sum_mul, sum_mul, ← sum_add_distrib]
    exact sum_congr rfl fun i _ => by ring
  rw [identity] at dom
  by_contra h
  have pos := mul_pos (sub_pos.mpr heavy) (lt_of_le_of_ne hT (Ne.symm h))
  linarith

#print axioms restrictFace
#print axioms excess
#print axioms universal
end VisibleCone
