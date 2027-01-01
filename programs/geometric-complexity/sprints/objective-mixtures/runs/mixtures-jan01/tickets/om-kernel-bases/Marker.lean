import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace BasisMarker
open Finset

/-- One positive marker coordinate in a basis. -/
theorem isolate {I : Type*} [Fintype I] [DecidableEq I]
    (c m : I → ℝ) (i : I) (unique : ∀ j, j ≠ i → m j = 0)
    (scale : m i = 1) : ∑ j, c j * m j = c i := by
  rw [sum_eq_single i]
  · simp [scale]
  · intro j _ hj
    simp [unique j hj]
  · simp

/-- Inside the mask, the total singleton deficit equals the outside mass.
    Pair errors have a bounded nonnegative total. -/
theorem totals (r t inside outside delta pairs pairOut surplus : ℝ)
    (singles : inside + outside = r*t) (deficit : delta = r*t-inside)
    (total : pairs + pairOut = r*(r-1)/2*t) (sign : 0 ≤ pairOut)
    (error : surplus = pairs-r*(r-1)/2*t+(r-1)*delta) :
    delta = outside ∧ surplus ≤ (r-1)*delta := by
  constructor <;> linarith

/-- A ray normalized by marker value one, with total outside mass E.
    g is the unperturbed word value and b is r-1. -/
theorem reading (g b E t e a w : ℝ) (hg : 0 ≤ g)
    (he : 0 ≤ e) (ha : 0 ≤ a) (le : e ≤ b*E) (la : a ≤ b*E)
    (lower : 1-b*E ≤ t) (upper : t ≤ 1+b*E)
    (expand : w = g*t-e+a) : |w-g| ≤ (g+1)*b*E := by
  rw [abs_le]
  constructor <;> nlinarith [mul_le_mul_of_nonneg_left lower hg,
    mul_le_mul_of_nonneg_left upper hg]

/-- Pure-ray normalization from the two distinguished labels. -/
theorem normalize (t p h b : ℝ) (hp : 0 ≤ p) (hh : 0 ≤ h)
    (pb : p ≤ b) (hb : h ≤ b) (marker : 1 = t-p+h) :
    1-b ≤ t ∧ t ≤ 1+b := by constructor <;> linarith

/-- Each of the four selected heads is uniformly random without replacement. -/
theorem background (l s : ℝ) (hl : 2 < l) :
    1-s*(2/l) + (s*(s-1)/2)*(6/(l*(2*l-1))) -
    (2/((2*l-1)*(l-1)))*((s-1)*(s-2)/2) =
    (s-l)*((2*l-3)*(s-l)+1)/(l*(2*l-1)*(l-1)) := by
  have a : 0 < 2*l-1 := by linarith
  have b : 0 < l-1 := by linarith
  have c : 0 < l := by linarith
  field_simp
  ring

/-- The nonhead margin, separated according to the nonhead mean. -/
theorem margins (x m q : ℝ) (hx : 0 ≤ x) :
    m*(1-m)+q ≤ (1-x)^2+(2*x-1)*m+q ∧
    (1 ≤ m → 1-m+q ≤ (1-x)^2+(2*x-1)*m+q) := by
  constructor
  · nlinarith [sq_nonneg (x+m-1)]
  · intro hm
    nlinarith [mul_nonneg hx (sub_nonneg.mpr hm)]

/-- Removing the marker contribution on a common tied row. -/
theorem remove (δ β η g z v : ℝ) :
    ((1-δ)*(β*g) + δ*z) - (1-δ)*(β-η)*v =
    δ*z + (1-δ)*(η*g + (β-η)*(g-v)) := by ring

/-- A single nonnegative product large at two entries cannot have a
    small cross entry while the opposite one is bounded above. -/
theorem rectangle (x y u v h B ε : ℝ) (hx : h ≤ x) (hy : h ≤ y)
    (hh : 0 ≤ h) (hu : 0 ≤ u) (hv : 0 ≤ v) (upper : v ≤ B)
    (sep : ε*B < h*h) (factor : x*y = u*v) : ε < u := by
  by_contra! bad
  have l := mul_le_mul hx hy hh (hh.trans hx)
  have r := mul_le_mul bad upper hv (hu.trans bad)
  linarith

#print axioms isolate
#print axioms totals
#print axioms reading
#print axioms normalize
#print axioms background
#print axioms margins
#print axioms remove
#print axioms rectangle
end BasisMarker
