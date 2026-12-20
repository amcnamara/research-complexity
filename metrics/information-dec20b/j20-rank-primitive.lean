import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace PrimitivePrice
open Finset

/-- For one eigenvalue l, take p to be the product of the others
    and B the trace raised to the number of other factors. -/
theorem minor (l p B : ℝ) (hl : 0 ≤ l) (hB : 0 < B) (hp : p ≤ B) :
    l*p/B ≤ l := by
  exact (div_le_iff₀ hB).2 (mul_le_mul_of_nonneg_left hp hl)

/-- Lower margin on a tested output after normalization, where t is
    the same test of the average output and q the block mass. -/
theorem margin (a t w q z : ℝ)
    (h : a ≤ t) (hw : 0 ≤ w) (hq : q ≤ 1) (hz : 0 ≤ z)
    (hy : w*t ≤ q*z) : w*a ≤ z := by
  nlinarith only [mul_le_mul_of_nonneg_left h hw, hy, mul_le_mul_of_nonneg_right hq hz]

/-- The row sum with one trace-completion error and off-diagonal errors. -/
theorem rowBudget {ι : Type*} (s : Finset ι) (b M e : ℝ) (a : ι → ℝ)
    (hM : 0 < M) (hb : 6*((s.card : ℝ)+1) ≤ M*b)
    (he : e ≤ (s.card : ℝ)/M) (ha : ∀ j ∈ s, a j ≤ 2/M) :
    e + ∑ j ∈ s, a j ≤ b/2 := by
  have h : ∑ j ∈ s, a j ≤ ∑ _j ∈ s, (2:ℝ)/M := sum_le_sum ha
  rw [sum_const, nsmul_eq_mul] at h
  have h' := add_le_add he h
  refine h'.trans ?_
  field_simp
  apply (div_le_iff₀ hM).2
  nlinarith only [hb]

/-- Over two steps a common inactive mass gives a lower bound on the
    expectation in any unit-vector direction in the qutrit example.
    u is squared inactive component, v is squared active component. -/
theorem reset (u v d : ℝ) (hu : 0 ≤ u) (hs : u+v = 1) (hd : d ≤ 1/2) :
    d/4 ≤ ((1-d)*u + (d/2)*v)/2 := by
  nlinarith only [hu, mul_le_mul_of_nonneg_right hd hu, congrArg (fun x => d*x) hs]

#print axioms minor
#print axioms margin
#print axioms rowBudget
#print axioms reset
end PrimitivePrice
