import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace FiberScore

/-- Dropping the error inputs changes a bounded expectation by at most
their conditional probability. -/
theorem success {p s bad a : ℝ}
    (hs : s ∈ Set.Icc (0 : ℝ) 1) (hb : bad ∈ Set.Icc (0 : ℝ) 1)
    (ha : 0 ≤ a) (mix : p = (1-a)*s+a*bad) :
    |p-s| ≤ a := by
  rw [show p-s = a*(bad-s) by rw [mix]; ring, abs_mul, abs_of_nonneg ha]
  have h : |bad-s| ≤ 1 := by
    obtain ⟨s₀,s₁⟩ := hs
    obtain ⟨b₀,b₁⟩ := hb
    exact abs_le.mpr ⟨by linarith, by linarith⟩
  exact (mul_le_mul_of_nonneg_left h ha).trans (le_of_eq (mul_one _))

/-- The planted numerator q is compared with r times the conditional
distinct mean p. Its mass m is compared with the same factor r. -/
theorem normalize {p s q m r d a : ℝ}
    (hp : |p| ≤ 1) (hm : 1/4 ≤ m)
    (num : |q-r*p| ≤ d) (den : |m-r| ≤ d)
    (drop : |p-s| ≤ a) : |q/m-s| ≤ 8*d+a := by
  have pos : 0 < m := by linarith
  have hd : 0 ≤ d := (abs_nonneg _).trans num
  have term : |(r-m)*p| ≤ d := by
    rw [abs_mul, abs_sub_comm]
    exact (mul_le_mul den hp (abs_nonneg _) hd).trans (le_of_eq (mul_one _))
  have bound : |q/m-p| ≤ 8*d := by
    rw [div_sub' pos.ne', abs_div, abs_of_pos pos]
    apply (div_le_iff₀ pos).mpr
    have sub : |q-m*p| ≤ 2*d := by
      rw [show q-m*p = (q-r*p)+(r-m)*p by ring]
      exact (abs_add_le _ _).trans (by linarith)
    nlinarith
  rw [show q/m-s = (q/m-p)+(p-s) by ring]
  exact (abs_add_le _ _).trans (add_le_add bound drop)

/-- A common offset cancels. Signed coefficients are paid in absolute
value, even if several terms are computed from shared observations. -/
theorem weight {I : Type*} (s : Finset I) (c good planted : I → ℝ)
    (a d : ℝ) (yes : 1 ≤ a + ∑ i ∈ s, c i * good i)
    (no : a + ∑ i ∈ s, c i * planted i ≤ 0)
    (near : ∀ i ∈ s, |good i - planted i| ≤ d) :
    1 ≤ (∑ i ∈ s, |c i|) * d := by
  have h : 1 ≤ ∑ i ∈ s, c i * (good i - planted i) := by
    simp only [mul_sub, sum_sub_distrib]
    linarith
  refine h.trans ((le_abs_self _).trans ((abs_sum_le_sum_abs _ s).trans ?_))
  rw [sum_mul]
  apply sum_le_sum
  intro i hi
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (near i hi) (abs_nonneg _)

#print axioms success
#print axioms normalize
#print axioms weight
end FiberScore
