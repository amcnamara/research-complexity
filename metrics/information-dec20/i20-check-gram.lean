import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace GramReview

/-- The cross-multiplied residual in one singular direction,
without any division by the singular value. -/
theorem envelope (b t z c : ℝ) :
    0 ≤ t^2*(1+c*b^2) + c*((z-b*t)^2*(1+c*b^2)-z^2) := by
  have h : t^2*(1+c*b^2) + c*((z-b*t)^2*(1+c*b^2)-z^2) =
      (t - c*b*(z-b*t))^2 := by ring
  rw [h]
  exact sq_nonneg _

/-- Common polynomial integral h controls exact mass p and atom
mass q. Relative error is preserved on both positive measures. -/
theorem quadrature (p q h u : ℝ) (hp : 0 ≤ p) (hu : 0 ≤ u)
    (small : u ≤ 1/2)
    (pq : (1-u)*p ≤ h) (qp : h ≤ (1+u)*p)
    (qq : (1-u)*q ≤ h) (pp : h ≤ (1+u)*q) :
    |q-p| ≤ 4*u*p := by
  have h₁ : 0 < 1-u := by linarith
  have h₂ : 0 < 1+u := by linarith
  rw [abs_le]
  constructor
  · apply le_of_mul_le_mul_left _ h₂
    linarith only [pq,pp,mul_nonneg hu hp,mul_nonneg (sq_nonneg u) hp]
  · apply le_of_mul_le_mul_left _ h₁
    linarith only [qp,qq,mul_nonneg (sub_nonneg.mpr small) (mul_nonneg hu hp)]

/-- A nonzero pair interaction in either orientation cancels against
the diagonal term of the log likelihood. -/
theorem signs (x y s : ℝ) (hx : x^2=1) (hy : y^2=1) (hs : s^2=1) :
    s*x*y - (x+s*y)^2/2 = -1 := by
  linarith only [hx, show s^2*y^2=1 by rw [hs,hy,mul_one]]

#print axioms envelope
#print axioms quadrature
#print axioms signs
end GramReview
