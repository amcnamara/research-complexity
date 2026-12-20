import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Crossover

/-- Adding a constant reference mass preserves both derivative identities.
Here a,b are derivatives before normalizing by Z+t. -/
theorem mixture (Z t a b m k c : ℝ)
    (h₁ : a = 2*(Z+t)*m) (h₂ : b = 4*(Z+t)*(k-c)) :
    (Z+t)*b-a^2 = 4*(Z+t)^2*(k-m^2-c) := by
  rw [h₁,h₂]
  ring

/-- Bad pieces outside a window about the global mean pay their own cost. -/
theorem tail (W m V r : ℝ) (hv : V ≤ r^2)
    (hd : W-m ≤ -r ∨ r ≤ W-m) (hr : 0 ≤ r) : 0 ≤ (W-m)^2-V := by
  rcases hd with h | h
  · nlinarith [mul_nonneg (show 0 ≤ -(W-m)-r by linarith)
      (show 0 ≤ -(W-m)+r by linarith)]
  · nlinarith [mul_nonneg (show 0 ≤ W-m-r by linarith)
      (show 0 ≤ W-m+r by linarith)]

/-- The active sum is bounded when the inactive sum is near both means. -/
theorem active (S W m a L : ℝ)
    (hm : -9*L ≤ 2*m ∧ 2*m ≤ 9*L)
    (hw : -L ≤ W-m ∧ W-m ≤ L)
    (ha : -L ≤ W-a ∧ W-a ≤ L)
    (hs : -L ≤ 2*a-S ∧ 2*a-S ≤ L) :
    -10*L ≤ S-W ∧ S-W ≤ 10*L := by
  constructor <;> linarith

/-- If the midpoint comparison fails then at an interior extremum of
g minus the corrected chord the derivative is in the controlled window.
x,y are the endpoint heights and t is the trimmed midpoint height. -/
theorem barrier (x y t r z D L s v : ℝ)
    (hz : 0 < z) (hD : 0 ≤ D)
    (hx : t ≤ x+3*L*z) (hy : t ≤ y+3*L*z)
    (hbad : x+y+D*z^2 < 2*t)
    (hr : y-x = 2*z*r) (hs : 0 ≤ s) (hs' : s ≤ 2*z)
    (hv : v = r+D*(z-s)) :
    -9*L ≤ v ∧ v ≤ 9*L := by
  have hd : D*z < 6*L := by
    by_contra! h
    nlinarith [mul_le_mul_of_nonneg_right h hz.le]
  have hn : 0 ≤ D*z^2 := mul_nonneg hD (sq_nonneg _)
  have h₁ : r < 3*L := by
    by_contra! h
    nlinarith [mul_le_mul_of_nonneg_right h hz.le]
  have h₂ : -3*L < r := by
    by_contra! h
    nlinarith [mul_le_mul_of_nonneg_right h hz.le]
  constructor <;> nlinarith [mul_nonneg hD hs, mul_le_mul_of_nonneg_left hs' hD]

#print axioms mixture
#print axioms tail
#print axioms active
#print axioms barrier
end Crossover
