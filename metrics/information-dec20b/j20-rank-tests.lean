import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace WholeTest
open Finset

/-- Absolute sum control against a bounded table. -/
theorem probe {ι : Type*} [Fintype ι] (z f : ι → ℝ) (b : ℝ)
    (hf : ∀ i, |f i| ≤ b) :
    |∑ i, z i * f i| ≤ (∑ i, |z i|) * b := by
  rw [sum_mul]
  apply le_trans (abs_sum_le_sum_abs _ _)
  apply sum_le_sum
  intro i _
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (hf i) (abs_nonneg _)

/-- Equation (6) after choosing the nearby prefix tests. z is the signed
residual, y its fitted counterpart and e is the difference of stored tests. -/
theorem transfer {ι : Type*} [Fintype ι] (z y a f e : ι → ℝ) (t α : ℝ)
    (ht : 0 ≤ t)
    (norm : ∑ i, |z i| ≤ 2)
    (err : ∑ i, |z i - y i| ≤ 4*α)
    (sim : ∀ i, |a i - f i - e i| ≤ t)
    (cap : ∀ i, |e i| ≤ 2)
    (old : |∑ i, z i * f i| ≤ 2*(42*α+64*t))
    (near : |∑ i, y i * e i| ≤ 2*t) :
    |∑ i, z i * a i| ≤ 2*(46*α+66*t) := by
  have h := probe z (fun i => a i - f i - e i) t sim
  have g := probe (fun i => z i - y i) e 2 cap
  simp only [mul_sub, sum_sub_distrib] at h
  simp only [sub_mul, sum_sub_distrib] at g
  rw [abs_le] at h g old near ⊢
  constructor <;> linarith [mul_le_mul_of_nonneg_right norm ht]

theorem choose (p b ξ τ n gap best est est' : ℝ)
    (test : p - b - ξ/4 ≤ best)
    (valid : best ≤ est + τ) (sel : est ≤ est') (valid' : est' ≤ gap + τ)
    (witness : gap ≤ 66*n*τ) (budget : 100*n*τ ≤ ξ) (small : τ ≤ n*τ)
    (h : 0 ≤ τ) : p ≤ b + ξ := by linarith

theorem gate (x y u v : ℝ) (unit : u^2 + v^2 = 1) :
    (x*u+y*v)^2 ≤ x^2+y^2 := by
  nlinarith [sq_nonneg (x*v-y*u), congrArg (fun a => (x^2+y^2)*a) unit]

#print axioms probe
#print axioms transfer
#print axioms choose
#print axioms gate
end WholeTest
