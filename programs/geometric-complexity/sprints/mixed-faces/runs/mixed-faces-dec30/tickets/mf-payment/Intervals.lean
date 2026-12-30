import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedIntervals
open Finset

theorem twoPatterns (a b c : ℝ) (h : a^2+b^2 ≤ c^2) :
    (a+b)^2 ≤ 2*c^2 := by
  nlinarith [sq_nonneg (a-b)]

/-- The fourth moment of a linear combination of independent signs.
Here u,v are the first two even moments before the last sign is added. -/
theorem fourth (u v a : ℝ) (h : v ≤ 3*u^2) :
    v + 6*a^2*u + a^4 ≤ 3*(u+a^2)^2 := by
  nlinarith [sq_nonneg (a^2)]

/-- The mixed moment bound follows by applying two Cauchy inequalities,
given the fourth moment bound nine. -/
theorem smallSupport (m r s w : ℝ)
    (step1 : m^2 ≤ r^2*w) (step2 : w^2 ≤ 9*s) :
    m^4 ≤ 9*s*r^4 := by
  have h := mul_self_le_mul_self (sq_nonneg m) step1
  have hn : 0 ≤ r^4 := by nlinarith [sq_nonneg (r^2)]
  have b := mul_le_mul_of_nonneg_right step2 hn
  linarith

/-- All terms off the selected span, with their original norm charges. -/
theorem projection {ι : Type*} (terms : Finset ι) (trace cost : ι → ℝ)
    (d r g : ℝ) (hg : 0 < g)
    (identity : (d-r)/4 = ∑ i ∈ terms, trace i)
    (each : ∀ i ∈ terms, 16*g*trace i ≤ cost i)
    (budget : ∑ i ∈ terms, cost i ≤ g*d) : 3*d/4 ≤ r := by
  have hs := (sum_le_sum each).trans budget
  rw [← mul_sum, ← identity] at hs
  apply le_of_mul_le_mul_left _ hg
  linarith

theorem charge (slots p d g e : ℝ)
    (hp : 0 < e)
    (lower : 3*p*d/4 ≤ slots * (768*g^2/e)) :
    e*p*d ≤ 1024*g^2*slots := by
  rw [← mul_div_assoc, le_div_iff₀ hp] at lower
  linarith

#print axioms twoPatterns
#print axioms fourth
#print axioms smallSupport
#print axioms projection
#print axioms charge
end MixedIntervals
