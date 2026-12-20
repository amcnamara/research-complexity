import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TimingReview

/-- The centered binary conditional expectation contracts even if
the latent marginal is biased. No division by the latent variance. -/
theorem variance (p e : ℝ)
    (he : 0 ≤ e) (he1 : e ≤ 1) :
    let q := e+(1-2*e)*p
    p*(1-p) ≤ q*(1-q) := by
  dsimp
  have h : 0 ≤ e*(1-e)*(1-2*p)^2 :=
    mul_nonneg (mul_nonneg he (sub_nonneg.mpr he1)) (sq_nonneg _)
  linarith only [h]

/-- A support with n+1 active coordinates survives each leave-one-out
projection with squared multiplier at most t^n. -/
theorem geometric (t : ℝ) (ht : 0 ≤ t) (hu : t ≤ 1) (n : ℕ) :
    ((n:ℝ)+1)*t^n*(1-t) ≤ 1-t^(n+1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h : t^(n+1) ≤ 1 := pow_le_one₀ ht hu
    have aux := mul_le_mul_of_nonneg_right h (sub_nonneg.mpr hu)
    have aux2 := mul_le_mul_of_nonneg_left ih ht
    push_cast
    rw [pow_succ t (n+1)]
    simp only [pow_succ] at aux aux2 ⊢
    linarith only [aux, aux2]

/-- Cauchy after integrating the unnormalized acceptance density.
mass is the unconditional success probability. -/
theorem selected (dist mass n loss energy : ℝ)
    (hm : 0 < mass) (hl : 0 < loss)
    (cs : (2*mass*dist)^2*n ≤ energy)
    (budget : loss*energy ≤ mass*(1-mass)) :
    4*mass*loss*dist^2*n ≤ 1-mass := by
  by_contra! h
  have large := mul_lt_mul_of_pos_left h hm
  have small := mul_le_mul_of_nonneg_left cs hl.le
  linarith only [large, small, budget]

#print axioms variance
#print axioms geometric
#print axioms selected
end TimingReview
