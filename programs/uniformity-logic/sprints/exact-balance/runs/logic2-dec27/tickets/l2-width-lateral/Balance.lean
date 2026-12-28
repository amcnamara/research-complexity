import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Algebra in the two branches of the prescribed-order argument. -/
namespace LateralBalance

open Finset

/-- Once a nonnegative residue representative is removed, divide both
coordinates by the determinant. The two coefficients below reconstruct
the prescribed order and total and are nonnegative beyond a threshold. -/
theorem fill (a b c d x y : ℤ)
    (h : 0 ≤ x) (hb : 1 ≤ b) (hd : 1 ≤ d)
    (hc : -c*y ≤ x) (ha : a*y ≤ x) :
    ∃ i j : ℤ, 0 ≤ i ∧ 0 ≤ j ∧
      i*a + j*c = (a*d+b*c)*x ∧ i*b - j*d = (a*d+b*c)*y := by
  refine ⟨d*x+c*y, b*x-a*y, ?_, ?_, ?_, ?_⟩
  · linarith only [hc, mul_le_mul_of_nonneg_right hd h]
  · linarith only [ha, mul_le_mul_of_nonneg_right hb h]
  · ring
  · ring

variable {V : Type} [Fintype V] [DecidableEq V]

/-- If the simultaneous test does not raise individual scores, it can
strictly lower the sign at at most one vertex of a balanced input with
live total at most two. The natural number of sheets is arbitrary. -/
theorem unique_loss (old test : V → ℤ)
    (bounded : ∑ v, old v ≤ 2)
    (mon : ∀ v, test v ≤ old v)
    (step : ∀ v, test v ≠ old v → test v + 2 ≤ old v)
    (sheets : ℤ) (pos : 0 < sheets)
    (cover : 0 ≤ sheets * ∑ v, test v) :
    ∀ u v, test u ≠ old u → test v ≠ old v → u = v := by
  intro u v hu hv
  by_contra different
  have nonneg : 0 ≤ ∑ v, test v := by
    by_contra! h
    exact (not_lt.mpr cover) (mul_neg_of_pos_of_neg pos h)
  have lower : 4 ≤ ∑ v, (old v - test v) := by
    calc
      (4 : ℤ) ≤ ∑ z ∈ ({u, v} : Finset V), (old z - test z) := by
        rw [sum_insert (by simp [different]), sum_singleton]
        linarith only [step u hu, step v hv]
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg (subset_univ _)
        (fun z _ _ => sub_nonneg.mpr (mon z))
  rw [sum_sub_distrib] at lower
  linarith only [lower, nonneg, bounded]

#print axioms fill
#print axioms unique_loss
end LateralBalance
