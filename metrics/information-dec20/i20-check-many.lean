import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel

namespace ManyReview
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- A local product reproduces the reversed remote product on this vector. -/
theorem reverse (A B R S : E →ₗ[ℝ] E) (x : E)
    (ha : ∀ y, ‖A y‖ = ‖y‖) (hs : ∀ y, ‖S y‖ = ‖y‖)
    (comm : A (S x) = S (A x)) :
    ‖A (B x) - S (R x)‖ ≤ ‖A x-R x‖ + ‖B x-S x‖ := by
  have h := norm_add_le (A (B x-S x)) (S (A x-R x))
  rw [ha, hs, map_sub, map_sub, comm, sub_add_sub_cancel, add_comm ‖B x-S x‖] at h
  exact h

theorem transfer (A B R S : E →ₗ[ℝ] E) (x : E)
    (ha : ∀ y, ‖A y‖ = ‖y‖) (hb : ∀ y, ‖B y‖ = ‖y‖)
    (hr : ∀ y, ‖R y‖ = ‖y‖) (hs : ∀ y, ‖S y‖ = ‖y‖)
    (c₁ : A (S x) = S (A x)) (c₂ : B (R x) = R (B x)) :
    ‖A (B x) + B (A x)‖ ≤ ‖R (S x) + S (R x)‖ + 2*(‖A x-R x‖ + ‖B x-S x‖) := by
  have e := reverse A B R S x ha hs c₁
  have f := reverse B A S R x hb hr c₂
  have h := norm_add_le (A (B x)-S (R x)) (B (A x)-R (S x))
  have l := norm_add_le ((A (B x)-S (R x))+(B (A x)-R (S x))) (R (S x)+S (R x))
  rw [show A (B x)-S (R x)+(B (A x)-R (S x))+(R (S x)+S (R x)) =
    A (B x)+B (A x) by abel] at l
  linarith only [e,f,h,l]

/-- The first four errors are bounded by sqrt(2d_i).
    The other three are the square roots of the CHSH deficits. -/
theorem aggregate (e f g h a b c D : ℝ)
    (budget : (e^2+f^2+g^2+h^2)/2 + a^2+b^2+c^2 ≤ D)
    (swaps : 2 ≤ 2*(e+f+h) + (6*a+2*(f+h)) + (6*b+2*(f+h)) + (6*c+2*(g+h))) :
    1/81 ≤ D := by
  linarith only [budget, swaps,
    sq_nonneg (81*e-2), sq_nonneg (81*f-6), sq_nonneg (81*g-2), sq_nonneg (81*h-8),
    sq_nonneg (162*a-6), sq_nonneg (162*b-6), sq_nonneg (162*c-6)]

#print axioms ManyReview.transfer
#print axioms ManyReview.aggregate
end ManyReview
