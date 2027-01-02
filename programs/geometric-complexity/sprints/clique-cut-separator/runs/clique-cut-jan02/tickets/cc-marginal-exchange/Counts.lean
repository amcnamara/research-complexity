import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ExchangeCounts

/-- Feasibility and count of the interior replacement. -/
theorem middle (m e t z : ℕ) (h : e ≤ t) (h' : t ≤ m-e) (hz : z ≤ e) :
    (t-e)+e ≤ m-e ∧ (t-e)+(e-z) = t-z := by omega

/-- x is the sum on the selected common sites, y on their complement in the
    nominal core cell. b bounds the absolute error in one count identity
    after multiplication by a square. -/
theorem small (x y t b : ℝ) (hy : 0 ≤ y) (he : x + y - t ≤ b) :
    -b ≤ t-x := by linarith

theorem large (x y t m n b : ℝ) (hy : y ≤ m-n) (he : -b ≤ x+y-t) :
    -b ≤ x-(n-(m-t)) := by linarith

theorem width (e f u v n : ℕ) (h : u ≤ e) (h' : v ≤ f) :
    n + v - (n-u) ≤ e + f := by omega

/-- The affine error from replacing a pair of cell counts uses two
    count equalities multiplied by linear functions. -/
theorem pair (x y u v : ℝ) :
    x*y-u*v = (x-u)*y+(y-v)*u := by ring

theorem within_cell (x u : ℝ) :
    x*(x-1)-u*(u-1) = (x-u)*(x+u-1) := by ring

theorem past_gap (x : ℝ) :
    (x-1)*(x-2)/2 = ((x-2)^2+(x-2))/2 := by ring

/-- A point retaining small allowance contradicts the loss estimate. -/
theorem allowance (A δ b loss : ℝ) (hd : 0 < δ)
    (hb : (A+1)*b ≤ δ/2)
    (lower : -(A*b) ≤ loss) (upper : loss ≤ -δ+b) : False := by
  linarith

#print axioms middle
#print axioms small
#print axioms large
#print axioms width
#print axioms pair
#print axioms within_cell
#print axioms past_gap
#print axioms allowance

end ExchangeCounts
