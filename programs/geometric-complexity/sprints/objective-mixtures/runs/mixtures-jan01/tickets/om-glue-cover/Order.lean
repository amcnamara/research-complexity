import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureOrder

/-- Exchange certificate at a common ordering. -/
theorem exchange (x y a b : ℝ) (hw : x < y) (hr : b < a) :
    x*a + y*b < x*b + y*a := by
  have h := mul_pos (sub_pos.mpr hw) (sub_pos.mpr hr)
  linarith

/-- One fixed preimage of a sum point works throughout all its ties. -/
theorem split (A B x y : ℝ) (hx : x ≤ A) (hy : y ≤ B) :
    x+y = A+B ↔ x = A ∧ y = B := by
  constructor
  · intro h
    exact ⟨by linarith, by linarith⟩
  · rintro ⟨rfl,rfl⟩
    rfl

/-- Extra choices at the variables with repeated signs. -/
theorem extra (b d : ℝ) (hd : 0 ≤ d) (hb : d ≤ b) :
    (b-d)*(b-d-1)/2 + 2*(b-d)*d + 2*d*(d-1)
      ≤ b*(b-1)/2 + 3*b*d/2 := by
  have h := mul_nonneg hd (sub_nonneg.mpr hb)
  linarith

/-- One-sided bits and paired bits with extra copies share the surplus. -/
theorem surplus (s d h : ℝ) (hs : 0 ≤ s) (hb : s+d ≤ 2*h+1)
    (hi : s ≤ h ∨ h+1 ≤ s) :
    s*d ≤ h*(h+1) := by
  have h₁ := mul_le_mul_of_nonneg_left hb hs
  rcases hi with l | r
  · have h₂ := mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr (show s ≤ h+1 by linarith))
    linarith
  · have h₂ := mul_nonneg (sub_nonneg.mpr r) (sub_nonneg.mpr (show h ≤ s by linarith))
    linarith

theorem even_surplus (s d h : ℝ) (hs : 0 ≤ s) (hb : s+d ≤ 2*h) :
    s*d ≤ h*h := by
  have h₁ := mul_le_mul_of_nonneg_left hb hs
  linarith [sq_nonneg (s-h)]

theorem mixed (h b e : ℝ) (hh : 0 ≤ h) (hb : 0 ≤ b) (he : e ≤ 1) :
    (h^2-5*h)*b/2 ≤ 2*b*h*(h-1) - 3*b*h*(h+e)/2 + e*b*h := by
  linarith [mul_nonneg (mul_nonneg hb hh) (sub_nonneg.mpr he)]

/-- The floor in the comparison survives the two-unpaired exceptional cases. -/
theorem reserve (b h : ℝ) (hb : 0 ≤ b) (hh : 1 ≤ h) (big : 8 ≤ b ∨ 7 ≤ h)
    (bi : 0 ≤ b*(b-1)) (hu : h = 1 ∨ 2 ≤ h) :
    2*b + 1 ≤ h*b*(b-1) + (h^2-5*h)*b/2 + 2*h*(h-1)*(h-2)/3
    := by
  rcases big with l | r
  · have h₀ := mul_nonneg (sub_nonneg.mpr l) hb
    have h₁ := mul_nonneg (sub_nonneg.mpr hh)
      (mul_nonneg hb (sub_nonneg.mpr (show 1 ≤ b by linarith)))
    have h₂ := mul_nonneg (sq_nonneg (2*h-5)) hb
    have h₃ : 0 ≤ h*(h-1)*(h-2) := by
      rcases hu with rfl | g
      · norm_num
      · exact mul_nonneg (mul_nonneg (by linarith) (by linarith)) (by linarith)
    linarith
  · have h₀ := mul_nonneg (show 0 ≤ h by linarith) bi
    have h₁ := mul_nonneg (mul_nonneg (sub_nonneg.mpr r) (show 0 ≤ h+2 by linarith)) hb
    have h₂ := mul_nonneg (mul_nonneg (show 0 ≤ h-7 by linarith)
      (show 0 ≤ h-1 by linarith)) (show 0 ≤ h-2 by linarith)
    have h₃ := mul_nonneg (sub_nonneg.mpr r) (show 0 ≤ h+4 by linarith)
    linarith

#print axioms exchange
#print axioms split
#print axioms extra
#print axioms surplus
#print axioms even_surplus
#print axioms mixed
#print axioms reserve

end MixtureOrder
