import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

/-! Squared norms for many fine states but only a constant number of
    coarse boundary types. -/
namespace Marked
open Finset

variable {I J : Type} [Fintype I] [Fintype J]

/-- Count leaf edges together with consecutive pairs of degree-two vertices. -/
theorem eligible (s a b pairs : ℕ) (degrees : s = 2*a+2+b)
    (chains : b ≤ pairs+(2*a+1)) : s ≤ 4*(pairs+a+2) := by omega

theorem capped (K a b : ℕ) :
    min K (a+b) ≤ min K a + min K b := by omega

theorem close (K a b : ℕ) (hk : K ≤ a+b) :
    K ≤ min K a + min K b := by omega

/-- A projected stack contributes its missing squared length, together
    with the portions removed by the attenuation at every column. -/
theorem localGap (s t x : I → ℝ) (w : J → ℝ) (z : ℝ)
    (proj : (∑ j, w j^2) + z = ∑ i, (t i*x i)^2)
    (factor : ∀ i, s i^2 + t i^2 = 1) :
    (∑ i, (s i*x i)^2) + (∑ j, w j^2) = (∑ i, x i^2) - z := by
  rw [eq_sub_iff_add_eq, add_assoc, proj, ← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  rw [mul_pow, mul_pow, ← add_mul, factor, one_mul]

/-- The normalized upper energy is a mean of products of child energies. -/
theorem fourth (p a b : I → ℝ) (h z : ℝ) (w : J → ℝ)
    (mass : ∑ i, p i = 1)
    (mean : ∑ i, p i*(a i*b i) = h)
    (loss : ∑ j, w j^2 = h-z) :
    (∑ i, p i*((1-(a i)^2)+(a i)^2*(1-(b i)^2))) +
      (∑ i, p i*(a i*b i-h)^2) + (∑ j, w j^2)*(h+z) = 1-z^2 := by
  have aux (i : I) : p i*((1-(a i)^2)+(a i)^2*(1-(b i)^2)) +
      p i*(a i*b i-h)^2 = p i*(1+h^2) - p i*(a i*b i)*(2*h) := by ring
  rw [← sum_add_distrib]
  simp_rw [aux]
  rw [sum_sub_distrib, ← sum_mul, ← sum_mul, mass, mean, loss]
  ring

theorem readout (s : ℝ) :
    2*(1+s)^2 + (1-s^2)^2 + (1-s^4) = 4*(1+s) := by ring

#print axioms eligible
#print axioms capped
#print axioms close
#print axioms localGap
#print axioms fourth
#print axioms readout
end Marked
