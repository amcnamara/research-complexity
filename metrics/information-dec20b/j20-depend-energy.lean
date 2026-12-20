import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace EnergyPin
open Finset
variable {I Ω : Type} [Fintype I] [Fintype Ω]

/-- Center the free-mask multiplier while retaining multiplier one on free letters. -/
theorem centered (p r : ℝ) (hr : (1-p)*r = p) :
    p + (1-p)*(-r) = 0 ∧ p + (1-p)*(-r)^2 = r := by
  constructor
  · linarith
  · nlinarith [congrArg (fun x : ℝ => x*r) hr]

/-- The finite variance identity conditional on the word and query. -/
theorem variance (μ : Ω → ℝ) (z : I → Ω → ℝ) (a : I → ℝ)
    (off : ∀ i j, i ≠ j → ∑ ω, μ ω * (z i ω * z j ω) = 0) :
    ∑ ω, μ ω * (∑ i, a i * z i ω)^2 =
      ∑ i, (a i)^2 * ∑ ω, μ ω * (z i ω)^2 := by
  classical
  have expand (ω : Ω) :
      μ ω * (∑ i, a i * z i ω)^2 =
        ∑ i, ∑ j, a i * a j * (μ ω * (z i ω * z j ω)) := by
    rw [sq, sum_mul, mul_sum]
    apply sum_congr rfl
    intro i _
    rw [mul_sum, mul_sum]
    apply sum_congr rfl
    intros
    ring
  simp_rw [expand]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  rw [sum_comm, sum_eq_single i]
  · simp_rw [← mul_sum, sq]
  · intro j _ hj
    rw [← mul_sum, off i j (Ne.symm hj), mul_zero]
  · simp

theorem energyBound (μ : Ω → ℝ) (z : I → Ω → ℝ) (a : I → ℝ) (r : ℝ)
    (off : ∀ i j, i ≠ j → ∑ ω, μ ω * (z i ω * z j ω) = 0)
    (diag : ∀ i, ∑ ω, μ ω * (z i ω)^2 ≤ r) :
    ∑ ω, μ ω * (∑ i, a i * z i ω)^2 ≤ (∑ i, (a i)^2)*r := by
  rw [variance μ z a off, sum_mul]
  exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (diag i) (sq_nonneg _)

#print axioms centered
#print axioms variance
#print axioms energyBound
end EnergyPin
