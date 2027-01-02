import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ShiftedPlane

/-- Expansion after clearing the denominator of a circular row. -/
theorem factor (t b c : ℝ) :
    (b+t*c)*((b+t*c)-(1+t^2)*b) = t*(t*(c^2-b^2)+(1-t^2)*b*c) := by ring

/-- Distributing the common constant preserves the combined loss. -/
theorem sharing (f g m n a : ℝ) :
    f+a*((m+n)/2-m)+(g+a*((m+n)/2-n)) = f+g := by ring

/-- Near the bisectors the product of the coordinates has large magnitude. -/
theorem bisector (b c : ℝ) (hu : b^2+c^2=1) (hd : |c^2-b^2| ≤ 1/10) :
    1/3 ≤ |b*c| := by
  by_contra! h
  have h₁ : (c^2-b^2)^2 ≤ (1/10:ℝ)^2 := by
    rw [← sq_abs (c^2-b^2)]
    nlinarith [abs_nonneg (c^2-b^2)]
  have h₂ : (b*c)^2 < (1/3:ℝ)^2 := by
    rw [← sq_abs (b*c)]
    nlinarith [abs_nonneg (b*c)]
  have h₃ : (c^2-b^2)^2+4*(b*c)^2 = 1 := by
    calc
      _ = (b^2+c^2)^2 := by ring
      _ = 1 := by rw [hu]; norm_num
  linarith

/-- The two tested losses are nonnegative for each shifted direction. -/
theorem cost (base other q : ℝ) (hb : 0 ≤ base) (ho : 0 ≤ other)
    (hq : q = other-base) : |q| ≤ base+other := by
  rw [hq]
  exact abs_le.mpr ⟨by linarith, by linarith⟩

#print axioms factor
#print axioms sharing
#print axioms bisector
#print axioms cost

end ShiftedPlane
