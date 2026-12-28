import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ClassSampler
open Finset
variable {ι : Type*} [Fintype ι]

theorem cauchy (x : ι → ℝ) :
    (∑ i, x i)^2 ≤ (Fintype.card ι : ℝ) * ∑ i, x i ^ 2 := by
  simpa using (sum_mul_sq_le_sq_mul_sq univ (fun _ : ι => (1:ℝ)) x)

/- x i is the mean absolute deviation in the transition probability
   for label i. The premise follows from spectral contraction and
   Cauchy-Schwarz on the uniform state space. -/
theorem partition (p x : ι → ℝ) (lam : ℝ) (mass : ∑ i, p i = 1)
    (cell : ∀ i, (x i)^2 ≤ lam^2 * (p i - (p i)^2)) :
    (∑ i, x i)^2 ≤ lam^2 * ((Fintype.card ι : ℝ)-1) := by
  have a := cauchy p
  rw [mass, one_pow] at a
  have b : (∑ i, x i ^ 2) ≤ ∑ i, lam^2 * (p i - (p i)^2) :=
    Finset.sum_le_sum (fun i _ => cell i)
  rw [← Finset.mul_sum, Finset.sum_sub_distrib, mass] at b
  apply (cauchy x).trans
  apply (mul_le_mul_of_nonneg_left b (Nat.cast_nonneg (Fintype.card ι))).trans
  linarith [mul_le_mul_of_nonneg_left a (sq_nonneg lam)]

/- Pointwise replacement before summing over prefix histories. -/
theorem oneRow (a b : ι → ℝ) (weight : ι → ℝ) (nonneg : ∀ i, 0 ≤ weight i) :
    |(∑ i, weight i * a i) - (∑ i, weight i * b i)| ≤
      ∑ i, weight i * |a i - b i| := by
  rw [← Finset.sum_sub_distrib]
  simp_rw [← mul_sub]
  apply (abs_sum_le_sum_abs _ _).trans
  exact le_of_eq (Finset.sum_congr rfl (fun i _ => by rw [abs_mul, abs_of_nonneg (nonneg i)]))

theorem residual (actual ideal outside t gap : ℝ)
    (diff : actual ≤ ideal + outside) (selected : t ≤ actual)
    (regular : ideal ≤ t-gap) : gap ≤ outside := by linarith

theorem separated (w t low high e : ℝ) (small : w ≤ low+e)
    (big : high ≤ w+t+e) (a : low ≤ 1/16) (b : 15/16 ≤ high)
    (cap : t ≤ 1/4) : 5/8 ≤ 2*e := by linarith

#print axioms cauchy
#print axioms partition
#print axioms oneRow
#print axioms residual
#print axioms separated
end ClassSampler
