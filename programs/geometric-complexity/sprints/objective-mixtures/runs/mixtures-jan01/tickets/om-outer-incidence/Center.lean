import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DirectCenter

variable {I : Type*}

theorem commonWeights (s : Finset I) (z : I → ℝ) (δ : ℝ)
    (he : 0 < (s.card : ℝ)) (hd : 0 < δ) (h : ∀ i ∈ s, |z i| ≤ δ) :
    (∀ i ∈ s, 0 ≤ (z i+δ)/(2*(s.card : ℝ)*δ)) ∧
    0 ≤ 1 - ∑ i ∈ s, (z i+δ)/(2*(s.card : ℝ)*δ) := by
  have hp := mul_pos (mul_pos (by norm_num : (0:ℝ) < 2) he) hd
  constructor
  · intro i hi
    exact div_nonneg (by linarith [(abs_le.mp (h i hi)).1]) hp.le
  · apply sub_nonneg.mpr
    rw [← Finset.sum_div, div_le_iff₀ hp]
    have h' : ∑ i ∈ s, (z i+δ) ≤ ∑ _i ∈ s, 2*δ :=
      Finset.sum_le_sum (fun i hi => by linarith [(abs_le.mp (h i hi)).2])
    rw [Finset.sum_const, nsmul_eq_mul] at h'
    linarith

theorem residual (s : Finset I) (a z : I → ℝ) (δ c d : ℝ)
    (hd : d ≠ 0) (v : ℝ) (hv : v = c-δ*∑ i ∈ s, a i) :
    (1-∑ i ∈ s, (z i+δ)/d)*v +
    (∑ i ∈ s, (z i+δ)/d*(v+d*a i)) = c+∑ i ∈ s, a i*z i := by
  have h (i : I) : (z i+δ)/d*(v+d*a i) =
      (z i+δ)/d*v + (a i*z i+δ*a i) := by
    rw [mul_add, ← mul_assoc _ d, div_mul_cancel₀ _ hd]
    ring
  simp only [h, Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.mul_sum]
  rw [hv]
  ring

theorem reweightedMass (mass θ new correction : ℝ) (h : θ*correction ≤ mass)
    (hn : 0 ≤ new) (ht : 0 ≤ θ) :
    0 ≤ mass + θ*(new-correction) := by linarith [mul_nonneg ht hn]

#print axioms commonWeights
#print axioms residual
#print axioms reweightedMass
end DirectCenter
