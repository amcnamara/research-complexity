import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace BalancedProfiles

/-- Formula for a geometric orientation at eV=X+q. -/
theorem base_loss (r X q c f S : ℝ) :
    2*((r-1)^2*(X+q)^2-q^2-2*S-f*c^2) -
      r*(r-1)*(X+q)^2 - r*(r-3)*(S+q^2) =
    (r-1)*(r-2)*(X^2-S+2*q*X)-2*S-2*f*c^2 := by ring

/-- A centered perturbation sees only the square of the signed imbalance. -/
theorem balanced (m d W e : ℝ) (hw : e*W=m+2*e) :
    -(e*W)*(m+1+d)+(m+1+d)^2/2+(e-1/2)*(2*d)
      - (-(e*W)*(m+1)+(m+1)^2/2) = d^2/2 := by
  rw [hw]
  ring

/-- A small count design matching mass, first and second factorial moments. -/
theorem strata (u s p : ℝ) :
    let c := (p-s)/8
    let b := (3*s-p)/4
    let a := u-b-c
    a+b+c = u ∧ 2*b+4*c = s ∧ 2*b+12*c = p := by
  dsimp
  constructor
  · ring
  constructor <;> ring

/-- Row and column totals of an alternating two-by-two square vanish on
    the selected part only when the square is monochromatic. -/
theorem monochrome (a b c d : ℝ)
    (h₁ : a-b = 0) (h₂ : d-c = 0) (h₃ : a-c = 0) :
    a = b ∧ a = c ∧ a = d := by
  exact ⟨sub_eq_zero.mp h₁, sub_eq_zero.mp h₃, by linarith⟩

/-- At a boundary all first-product contributions are unchanged.
    Any positive future factor detects a discrepancy in the second product. -/
theorem distinguish (q x y u : ℝ) (hu : 0 < u) (h : x ≠ y) :
    q+x*u ≠ q+y*u := by
  intro he
  exact h (mul_right_cancel₀ hu.ne' (add_left_cancel he))

#print axioms base_loss
#print axioms balanced
#print axioms strata
#print axioms monochrome
#print axioms distinguish

end BalancedProfiles
