import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Contrast

/-- At a centered triple, two entries are of the same weak sign.
    This gives the sharp bound on its absolute sum. -/
theorem triple (x y z D : ℝ) (h : x+y+z=0)
    (hx : |x-y| ≤ D) (hy : |y-z| ≤ D) (hz : |z-x| ≤ D) :
    3*(|x|+|y|+|z|) ≤ 4*D := by
  rcases abs_le.mp hx with ⟨a,b⟩
  rcases abs_le.mp hy with ⟨c,d⟩
  rcases abs_le.mp hz with ⟨e,f⟩
  rcases le_total x 0 with hx' | hx' <;>
    rcases le_total y 0 with hy' | hy' <;>
    rcases le_total z 0 with hz' | hz' <;>
    simp only [abs_of_nonpos, abs_of_nonneg, *] <;> linarith

/-- Multiplying a contrast by values in a translated interval. -/
theorem lower (a b D : ℝ) (hl : -D ≤ b) (hu : b ≤ D) :
    -(|a| * D) ≤ a*b := by
  rcases le_total a 0 with h | h
  · rw [abs_of_nonpos h]
    linarith [mul_le_mul_of_nonpos_left hu h]
  · rw [abs_of_nonneg h]
    linarith [mul_le_mul_of_nonneg_left hl h]

/-- A full edge term after moving the second triple to midrange. -/
theorem edge (x y z u v w D E : ℝ) (h : x+y+z=0)
    (hx : |x-y| ≤ D) (hy : |y-z| ≤ D) (hz : |z-x| ≤ D)
    (he : 0 ≤ E) (hu : |u| ≤ E/2) (hv : |v| ≤ E/2) (hw : |w| ≤ E/2) :
    0 ≤ (D/2)*(E/2) + 3/8*(x*u+y*v+z*w) := by
  have habs := mul_le_mul_of_nonneg_right (triple x y z D h hx hy hz) he
  linarith [lower x u (E/2) (abs_le.mp hu).1 (abs_le.mp hu).2,
    lower y v (E/2) (abs_le.mp hv).1 (abs_le.mp hv).2,
    lower z w (E/2) (abs_le.mp hw).1 (abs_le.mp hw).2]

theorem mean (a b lo hi : ℝ) (ha : 0 ≤ a+lo) (hb : 0 ≤ b-hi) :
    (hi-lo)/2 ≤ (a+b)/2 := by linarith

theorem bit : (1/2:ℝ)^2 - 3/8*((2/3)^2+2*(1/3)^2) = 0 := by ring

#print axioms triple
#print axioms lower
#print axioms edge
#print axioms mean
#print axioms bit
end Contrast
