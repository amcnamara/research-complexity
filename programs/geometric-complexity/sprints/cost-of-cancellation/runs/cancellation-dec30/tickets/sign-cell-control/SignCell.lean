import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Local identities for the sign-box control. No imported rank bound. -/
namespace SignCell

/-- The cut indicator also separates into three terms. -/
theorem cut (a s r : ℝ) :
    (1-a)*s*(1-r) + a*(1-s)*r = s*(1-r) - a*s + a*r := by ring

/-- Cost in squared readings at a corner. -/
theorem corner (s t : ℝ) (hs : s^2 = 1) (ht : t^2 = 1) :
    2 * (1-s*t) = (s-t)^2 := by nlinarith

/-- A reflection peels off two nonnegative products. -/
theorem fold (x y : ℝ) :
    (x-y)^2 - (|x|-|y|)^2 =
      4 * (max x 0 * max (-y) 0 + max (-x) 0 * max y 0) := by
  rcases le_total 0 x with hx | hx <;> rcases le_total 0 y with hy | hy
  · rw [abs_of_nonneg hx, abs_of_nonneg hy, max_eq_left hx, max_eq_left hy,
      max_eq_right (neg_nonpos.mpr hx), max_eq_right (neg_nonpos.mpr hy)]
    ring
  · rw [abs_of_nonneg hx, abs_of_nonpos hy, max_eq_left hx, max_eq_right hy,
      max_eq_right (neg_nonpos.mpr hx), max_eq_left (neg_nonneg.mpr hy)]
    ring
  · rw [abs_of_nonpos hx, abs_of_nonneg hy, max_eq_right hx, max_eq_left hy,
      max_eq_left (neg_nonneg.mpr hx), max_eq_right (neg_nonpos.mpr hy)]
    ring
  · rw [abs_of_nonpos hx, abs_of_nonpos hy, max_eq_right hx, max_eq_right hy,
      max_eq_left (neg_nonneg.mpr hx), max_eq_left (neg_nonneg.mpr hy)]
    ring

/-- Four separable weights, with the constant from the final folded pair removed. -/
theorem interpolate (L T x y d : ℝ) :
    ((L+x)*(T+y)*((2*d+1)^2-1) + (L+x)*(T-y)*((2*d-1)^2-1) +
     (L-x)*(T+y)*((2*d-1)^2-1) + (L-x)*(T-y)*((2*d+1)^2-1)) / 16 =
    L*T*d^2 + x*y*d := by ring

/-- Seven products paired against an arbitrary output matrix. -/
theorem products (a b c d e f g h u v w z : ℝ) :
    (a*e+b*g)*u + (a*f+b*h)*v + (c*e+d*g)*w + (c*f+d*h)*z =
    (a+d)*(e+h)*(u+z) + (c+d)*e*(w-z) + a*(f-h)*(v+z) +
    d*(g-e)*(u+w) + (a+b)*h*(v-u) + (c-a)*(e+f)*z + (b-d)*(g+h)*u := by
  ring

/-- The first line holds the genuine right inputs. Only those seven recurse. -/
theorem complete (e f g h : ℝ) :
    ((e+h)^2 + e^2 + (f-h)^2 + (g-e)^2 + h^2 + (e+f)^2 + (g+h)^2) +
    ((e-h)^2 + (f+h)^2 + (g+e)^2 + (e-f)^2 + (g-h)^2 + 3*f^2 + 3*g^2) =
    7 * (e^2 + f^2 + g^2 + h^2) := by ring

/-- Number of additional scalar squares at recursion depth d. -/
def extras : ℕ → ℕ
  | 0 => 0
  | d+1 => 7 * extras d + 7 * 4^d

theorem extras_count (d : ℕ) : 3 * extras d + 7 * 4^d = 7 * 7^d := by
  induction d with
  | zero => rfl
  | succ d ih =>
    rw [extras, pow_succ, pow_succ]
    linarith

#print axioms cut
#print axioms corner
#print axioms fold
#print axioms interpolate
#print axioms products
#print axioms complete
#print axioms extras_count
end SignCell
