import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Resonance
open Finset

/-- Two independent conditional bridge draws. -/
theorem twoCopy {I : Type*} [Fintype I] (p x : I → ℝ)
    (norm : ∑ i, p i = 1) :
    (∑ i, p i * ∑ j, p j * (x i - x j)^2) =
      2 * ((∑ i, p i * x i ^ 2) - (∑ i, p i * x i)^2) := by
  have row (i : I) : (∑ j, p j * (x i - x j)^2) =
      x i^2 - 2 * x i * (∑ j, p j * x j) + ∑ j, p j * x j^2 := by
    calc
      _ = ∑ j, (x i^2 * p j - 2 * x i * (p j * x j) + p j * x j^2) :=
        sum_congr rfl fun j _ => by ring
      _ = _ := by rw [sum_add_distrib, sum_sub_distrib, ← mul_sum,
                       ← mul_sum, norm, mul_one]
  calc
    _ = ∑ i, (p i * x i^2 - (p i * x i) * (2 * ∑ j, p j * x j)
          + p i * (∑ j, p j * x j^2)) := by
        apply sum_congr rfl
        intro i _
        rw [row]
        ring
    _ = _ := by
      rw [sum_add_distrib, sum_sub_distrib, ← sum_mul, ← sum_mul, norm]
      ring

/-- Any shift moment used to create a sine signal also pays
    a cosine deficit. The hypotheses are the two test errors
    and the second moment bound from the Gaussian representation. -/
theorem signal (d e c s m : ℝ)
    (hd : 0 ≤ d) (h1 : d ≤ 1) (he : e ≤ 4*d)
    (hm : m^2 ≤ 2*e) (hs : (s-m)^2 ≤ (4*d)^2)
    (hc : c^2 ≤ 16*s^2) : c^2 ≤ 768*d := by
  nlinarith [sq_nonneg (s-2*m), mul_nonneg hd (sub_nonneg.mpr h1)]

/-- Normalization of one forward transition reweighted by backward mass. -/
theorem conditionStep (p a b z : ℝ) (hz : 0 < z)
    (recurrence : p*a + (1-p)*b = z) :
    p*a/z + (1-p)*b/z = 1 := by
  rw [← add_div, recurrence, div_self hz.ne']

#print axioms twoCopy
#print axioms signal
#print axioms conditionStep
end Resonance
