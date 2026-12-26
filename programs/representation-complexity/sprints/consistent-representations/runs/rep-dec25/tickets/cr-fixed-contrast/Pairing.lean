import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace Pairing
open Finset
variable {I : Type} [Fintype I]

def entry (a b : I → ℝ) (z : ℝ) (i j : I) : ℝ :=
  (z + ∑ k, (a k)^2) * b i * b j - b i * a j - a i * b j

/-- A unit pairing allows a change of squared norm with a correction
    that only uses products of total exponent zero. -/
theorem correction (a b : I → ℝ) (z : ℝ)
    (unity : ∑ i, a i*b i = 1) :
    (∑ i, (a i)^2) + (∑ i, ∑ j, entry a b z i j * a i * a j) = z := by
  have aux (i j : I) : entry a b z i j * a i * a j =
      ((z + ∑ k, (a k)^2)*(a i*b i))*(a j*b j) -
        (a i*b i)*(a j)^2 - (a i)^2*(a j*b j) := by unfold entry; ring
  simp_rw [aux, sum_sub_distrib, ← mul_sum, unity, mul_one, ← sum_mul]
  rw [unity, ← mul_sum, unity]
  ring

/-- Both scalar signs of each normalized entry suffice. -/
theorem polarize (p q s n : ℝ) :
    (1+n*s)*(p+q)^2+(1-n*s)*(p-q)^2 =
      2*p^2+2*q^2+4*n*(s*p*q) := by ring

theorem readout (a b : I → ℝ) (z n : ℝ)
    (card : (Fintype.card I : ℝ) = n)
    (unity : ∑ i, a i*b i = 1) :
    (∑ i, ∑ j, ((1+n*entry a b z i j)*(a i+a j)^2+
                 (1-n*entry a b z i j)*(a i-a j)^2)) = 4*n*z := by
  have aux (i j : I) :
      (1+n*entry a b z i j)*(a i+a j)^2+
      (1-n*entry a b z i j)*(a i-a j)^2 =
      2*(a i)^2+2*(a j)^2+4*n*(entry a b z i j*a i*a j) :=
    polarize _ _ _ _
  simp_rw [aux, sum_add_distrib, ← mul_sum, sum_const, card_univ, nsmul_eq_mul, card]
  simp only [← mul_sum]
  linear_combination 4*n * correction a b z unity

#print axioms correction
#print axioms polarize
#print axioms readout
end Pairing
