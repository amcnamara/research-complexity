import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CyclicProbes

/-- At a fixed row the same translated deficit occurs in both columns. -/
theorem column_difference (x a b z : ℝ) :
    ((a-b)*x*(1-b) + z) - ((a-b)*x*(0-b) + z) = (a-b)*x := by ring

/-- Complementarity on a whole orbit kills every later signed combination. -/
theorem orbit_zero {ι : Type*} (s : Finset ι) (f g : ι → ℝ)
    (live : ∀ i ∈ s, ∃ b : ℝ, 0 < b ∧ b * g i = 0) :
    (∑ i ∈ s, f i * g i) = 0 := by
  apply Finset.sum_eq_zero
  intro i hi
  obtain ⟨b, hb, hz⟩ := live i hi
  have h := (mul_eq_zero.mp hz).resolve_left (ne_of_gt hb)
  rw [h, mul_zero]

/-- After a cyclic reindexing a short period forces a mode to vanish. -/
theorem period_zero {K : Type*} [Field K] (z a : K)
    (hz : z ≠ 1) (h : z * a = a) : a = 0 := by
  by_contra ha
  exact hz (mul_right_cancel₀ ha (h.trans (one_mul a).symm))

/-- Charge an orbit by its size over all eligible modes combined. -/
theorem charge {ι κ : Type*} (modes : Finset ι) (orbits : Finset κ)
    (eligible : ι → κ → ℕ) (cost : κ → ℕ)
    (per : ∀ j ∈ orbits, ∑ i ∈ modes, eligible i j = cost j) :
    (∑ i ∈ modes, ∑ j ∈ orbits, eligible i j) = ∑ j ∈ orbits, cost j := by
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl per

/-- Numerical tradeoff after averaging the logarithm of each fiber size. -/
theorem trade (t p q r e loss : ℝ)
    (h : t * (p*q - loss) ≤ (r-e) + q*e) :
    t*p*q ≤ r + (q-1)*e + t*loss := by linarith

#print axioms column_difference
#print axioms orbit_zero
#print axioms period_zero
#print axioms charge
#print axioms trade
end CyclicProbes
