import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

open Finset
namespace Timing

/-- From all subset moments to one product. No independence hypothesis.
    For signs use c = cosh t, s = sinh t, Q = 2^q and d = 2^(-rank/2). -/
theorem tilt {ι Ω : Type*} [DecidableEq ι] (I : Finset ι) (W : Finset Ω)
    (p : Ω → ℝ) (z : Ω → ι → ℝ) (Q d c s : ℝ) (hc : 0 ≤ c) (hs : 0 ≤ s)
    (mom : ∀ J ∈ I.powerset, ∑ w ∈ W, p w * ∏ i ∈ J, z w i ≤ Q * d ^ J.card) :
    ∑ w ∈ W, p w * ∏ i ∈ I, (s * z w i + c) ≤ Q * (s * d + c) ^ I.card := by
  conv_rhs => rw [← prod_const]
  simp only [prod_add, mul_sum, prod_mul_distrib, prod_const, mul_pow]
  rw [sum_comm]
  apply sum_le_sum
  intro J hJ
  calc
    _ = (s ^ J.card * c ^ (I \ J).card) *
        (∑ w ∈ W, p w * ∏ i ∈ J, z w i) := by
      rw [mul_sum]
      apply sum_congr rfl
      intro w _
      ac_rfl
    _ ≤ (s ^ J.card * c ^ (I \ J).card) * (Q * d ^ J.card) :=
      mul_le_mul_of_nonneg_left (mom J hJ) (mul_nonneg (pow_nonneg hs _) (pow_nonneg hc _))
    _ = _ := by ac_rfl

#print axioms tilt
end Timing
