import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SpectralBackground

theorem activation (m : ℝ) (hm : |m| ≤ 1) :
    0 ≤ (1-m^2)/2 ∧ (1-m^2)/2 ≤ 1-|m| := by
  have h := mul_self_le_mul_self (abs_nonneg _) hm
  rw [abs_mul_abs_self] at h
  have he : |m|^2 = m^2 := sq_abs _
  constructor <;> nlinarith [sq_nonneg (1-|m|)]

theorem posterior (w u p q : ℝ) :
    q * (w*u/p) = w*u*(q/p) := by
  simp only [div_eq_mul_inv]
  ring

theorem frozenShift (a b f g c d : ℝ) :
    ((a+f+b)*(c+g+d)-(a+f-b)*(c+g-d))/2 =
    a*d+b*c+f*d+b*g := by ring

theorem perturb (t a u v g h s : ℝ) :
    (u+s*g)*(v+s*h)-(t-a+u*v) = a-t+s*(u*h+v*g)+s^2*g*h := by ring

theorem retained (R M H E a c : ℝ) (hc : 0 < c)
    (h0 : a ≤ H) (h1 : c*H ≤ E)
    (h2 : E-c*a/4 ≤ M) (h3 : M/2-c*a/8 ≤ R) : c*a/4 ≤ R := by
  linarith [mul_le_mul_of_nonneg_left h0 hc.le]

#print axioms activation
#print axioms posterior
#print axioms frozenShift
#print axioms perturb
#print axioms retained
end SpectralBackground
