import Mathlib.Algebra.Group.Defs
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Abel

namespace OrderInnovation

/-- Three legal differences starting at a translated state.
The endpoint increment e changes only the count. -/
theorem cycle {A : Type} [AddCommGroup A] (h : A → ℂ) (r a b c d f g e : A)
    (he : a-b+c-d+f-g=e) :
    (h (r+a)-h (r+b)) +
      (h (r+a-d+c)-h (r+a-d+d)) +
      (h (r+a-d+c-g+f)-h (r+a-d+c-g+g)) =
        h (r+b+e)-h (r+b) := by
  have h1 : r+a-d+d = r+a := by abel
  have h2 : r+a-d+c-g+g = r+a-d+c := by abel
  have h3 : r+a-d+c-g+f = r+b+e := by rw [← he]; abel
  rw [h1,h2,h3]
  abel

/-- The reference probabilities times the centered innovations
extract the signed cycle with exactly the regression variance. -/
theorem gain (p a b c d f g : ℝ) :
    p/3*((1-p)/3)*(a+c+f)+(1-p)/3*(-p/3)*(b+d+g)
    = (p*(1-p)/9)*(a-b+c-d+f-g) := by ring

/-- Symmetrizing the order: the conditional-mean difference telescopes. -/
theorem symmLoss (x y : ℂ) :
    ‖x-y‖^2 = ‖x‖^2 - ‖y‖^2 - 2*((x-y)*star y).re := by
  rw [← Complex.normSq_eq_norm_sq, ← Complex.normSq_eq_norm_sq,
      ← Complex.normSq_eq_norm_sq]
  simp only [Complex.normSq_apply, Complex.sub_re, Complex.sub_im, Complex.mul_re,
             Complex.star_def, Complex.conj_re, Complex.conj_im]
  ring

/-- Gaussian interpolation cancels the transport and second-order terms. -/
theorem balance (v t s f g : ℂ) :
    t^2*v*(2*s-1)/2*f - Complex.I*t*(v*g+Complex.I*t*(1-s)*v*f)
       + Complex.I*t*v*g - t^2*v/2*f = 0 := by
  linear_combination t^2*(s-1)*v*f * Complex.I_sq

#print axioms cycle
#print axioms gain
#print axioms symmLoss
#print axioms balance
end OrderInnovation
