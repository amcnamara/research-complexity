import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ObservationRepair

/-- A forbidden compatible observation with high normalized likelihood
forces enough forbidden mass to charge the entire leaf for this input. -/
theorem charge (a b w p m τ : ℝ) (ha : 0 ≤ a) (hw : 0 ≤ w)
    (hm : 0 ≤ m) (hp : m ≤ p) (ht : 0 ≤ τ) (hb : τ*w ≤ b) :
    m*τ*(a*w) ≤ p*(a*b) := by
  have g := mul_le_mul hp hb (mul_nonneg ht hw) (hm.trans hp)
  nlinarith [mul_le_mul_of_nonneg_left g ha]

/-- Aggregate the two exceptional sends in one input row. The high
cost is measured by forbidden mass. The low cost uses the total
likelihood over all observations, including the impossible ones. -/
theorem rowBound {I : Type} [Fintype I] (low high weight bad : I → ℝ)
    (m τ k e : ℝ) (hm : 0 < m) (ht : 0 < τ)
    (hl : ∀ i, low i ≤ τ * weight i)
    (hh : ∀ i, m*τ * high i ≤ bad i)
    (sumw : ∑ i, weight i = k)
    (sumb : ∑ i, bad i ≤ e) :
    ∑ i, (low i + high i) ≤ τ*k + e/(m*τ) := by
  rw [Finset.sum_add_distrib]
  apply add_le_add
  · rw [← sumw, Finset.mul_sum]
    exact Finset.sum_le_sum fun i _ => hl i
  · apply (le_div_iff₀ (mul_pos hm ht)).mpr
    rw [mul_comm, Finset.mul_sum]
    exact le_trans (Finset.sum_le_sum fun i _ => hh i) sumb

/-- Factorization of the protocol kernel, normalized even on pairs
with zero source probability, gives total leaf weight |Y|. -/
theorem normalize {I Y : Type} [Fintype I] [Fintype Y]
    (a : I → ℝ) (b : I → Y → ℝ) (h : ∀ y, ∑ i, a i*b i y = 1) :
    ∑ i, a i*(∑ y, b i y) = (Fintype.card Y : ℝ) := by
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  simp [h]

#print axioms charge
#print axioms rowBound
#print axioms normalize
end ObservationRepair
