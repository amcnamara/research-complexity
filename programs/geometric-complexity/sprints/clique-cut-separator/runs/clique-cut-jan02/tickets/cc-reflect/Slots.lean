import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Polynomial.Degree.Domain
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ReflectSlots
open Polynomial

/-- Once interpolation holds, a separated polynomial which reads one on the
translated diagonal has constant factors. Here p is already translated. -/
theorem diagonal (p q : Polynomial ℝ) (h : p*q = 1) :
    p = C (p.coeff 0) ∧ q = C (q.coeff 0) := by
  have hdeg := natDegree_mul (left_ne_zero_of_mul_eq_one h) (right_ne_zero_of_mul_eq_one h)
  rw [h, natDegree_one] at hdeg
  exact ⟨eq_C_of_natDegree_eq_zero (by omega), eq_C_of_natDegree_eq_zero (by omega)⟩

/-- The forced high coefficient on mixed parities after the low term is fixed. -/
theorem force (d s c : ℝ) (hs : s^2 = 1) (hne : d ≠ s)
    (low : d^2 - (d-s)*c = 1) : c = d+s := by
  apply sub_eq_zero.mp
  apply (mul_eq_zero.mp (show (d-s)*(c-(d+s)) = 0 by nlinarith)).resolve_left
  exact sub_ne_zero.mpr hne

def det (a b c d e f g h i : ℝ) : ℝ := a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

/-- Two separated products cannot supply a nonzero three-point determinant. -/
theorem two (a b c d e f x y z u v w : ℝ) :
    det (a*x+d*u) (a*y+d*v) (a*z+d*w)
        (b*x+e*u) (b*y+e*v) (b*z+e*w)
        (c*x+f*u) (c*y+f*v) (c*z+f*w) = 0 := by
  unfold det
  ring

/-- Same-parity blocks are ordinary differences, both mixed blocks shift the
difference by the same amount. -/
theorem mixed (a b c x y z s : ℝ) (hab : b ≠ a) (hxy : x ≠ y) (hs : s ≠ 0) :
    det (a-x) (a-y) (a-z+s)
        (b-x) (b-y) (b-z+s)
        (c-x+s) (c-y+s) (c-z) ≠ 0 := by
  have h : det (a-x) (a-y) (a-z+s)
               (b-x) (b-y) (b-z+s)
               (c-x+s) (c-y+s) (c-z) = 2*s*(b-a)*(x-y) := by
    unfold det
    ring
  rw [h]
  exact mul_ne_zero (mul_ne_zero (mul_ne_zero two_ne_zero hs)
    (sub_ne_zero.mpr hab)) (sub_ne_zero.mpr hxy)

#print axioms diagonal
#print axioms force
#print axioms two
#print axioms mixed
end ReflectSlots
