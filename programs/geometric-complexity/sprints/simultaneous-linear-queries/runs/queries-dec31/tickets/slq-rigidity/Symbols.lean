import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/-!
The deterministic symbol-weight summation behind boundary.md (25).
I indexes copies at a node. At each of three incidences, partners
are compatible unmarked copies in other branches. Joint probabilities
are bounded individually, including for adaptive routes.
-/

open Finset
namespace SLQRigidity

theorem crossMass {I : Type*} [Fintype I]
    (partners : I → Fin 3 → Finset I)
    (a : I → ℝ) (p : I → I → ℝ) (R cap : ℝ)
    (ha : ∀ i, 0 ≤ a i) (hR : 0 ≤ R)
    (joint : ∀ i k, ∀ j ∈ partners i k, p i j ≤ R * a i * a j)
    (light : ∀ i k, ∑ j ∈ partners i k, a j ≤ cap) :
    ∑ i, ∑ k, ∑ j ∈ partners i k, p i j ≤ 3 * R * (∑ i, a i) * cap := by
  have row (i : I) (k : Fin 3) : ∑ j ∈ partners i k, p i j ≤ R * a i * cap := by
    calc
      _ ≤ ∑ j ∈ partners i k, R * a i * a j := sum_le_sum (joint i k)
      _ ≤ _ := by
        rw [← mul_sum]
        exact mul_le_mul_of_nonneg_left (light i k) (mul_nonneg hR (ha i))
  calc
    _ ≤ ∑ i, ∑ _k : Fin 3, R * a i * cap :=
      sum_le_sum fun i _ => sum_le_sum fun k _ => row i k
    _ = _ := by
      simp only [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul,
        Nat.cast_ofNat, ← mul_sum, ← sum_mul]
      ring

#print axioms crossMass
end SLQRigidity
