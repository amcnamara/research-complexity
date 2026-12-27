import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace LogLoss

/-- Scalar margin after cloud averaging, one lazy step and paying for
the off-constant norm in the zig-zag operation. -/
theorem spectral (p : ℝ) (lo : 0 ≤ p) (hi : p ≤ 1) :
    (1 - p)/16 + (p^8 - 1/4 + (1 - p^16)/1024) ≤
       p^2 * (2*p - 1 - 1/4) := by
  have step : ∀ n : ℕ, 1 - p^n ≤ n * (1-p) := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      have hp : p^n ≤ 1 := pow_le_one₀ lo hi
      rw [pow_succ, Nat.cast_succ]
      nlinarith [mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr hi)]
  have h3 : p^2*(1-p) ≤ 4/27 := by
    nlinarith [mul_nonneg (sq_nonneg (p-2/3)) (show 0 ≤ p+1/3 by linarith)]
  have h4 : 1/10 ≤ 1/4+p/4-p^2+p^3+p^4+p^5+p^6+p^7 := by
    linarith [pow_nonneg lo 4, pow_nonneg lo 5, pow_nonneg lo 6,
      pow_nonneg lo 7, show p^2-p^3 ≤ 4/27 by linarith]
  have lower := mul_le_mul_of_nonneg_left h4 (sub_nonneg.mpr hi)
  have tail := step 16
  norm_num at tail
  nlinarith

theorem energy (a b e gain : ℝ) (hb : 0 ≤ b)
    (upper : e ≤ 16*a + 4*b) (lower : a/16 + b/8 ≤ gain) :
    e/256 ≤ gain := by linarith

theorem lowNorm (mass value : ℝ) (m : 0 ≤ mass)
    (cut : (mass/4)^2 ≤ 8*value*mass) :
    mass ≤ 128*value ∨ mass = 0 := by
  rcases m.eq_or_lt with h | h
  · exact Or.inr h.symm
  apply Or.inl
  apply le_of_mul_le_mul_right _ h
  nlinarith

theorem perturb (q : ℝ) (h : 0 ≤ q) (u : q ≤ 1) :
    let b : ℝ := 1/4096
    b*q/256 ≤ 2*b*q*(1/128-1/4096) - 4*b^2*q^2 := by
  dsimp
  nlinarith [mul_nonneg h (sub_nonneg.mpr u)]

/-- Combine the two potential comparisons for an approximate minimizer.
The parameters a and r stand for the penalty scale AL and the bit gain R.
The error z includes both the perturbation and the near-minimum cost. -/
theorem close (a r d e u t j f g v z : ℝ)
    (e0 : 0 ≤ e) (d0 : 0 ≤ d) (a0 : 0 ≤ a)
    (absorb : (2:ℝ)^18 * r ≤ a/256)
    (tiny : r*t ≤ 2^18*r*(e+d) + z)
    (omitted : v - 5*a*d ≤ f)
    (push : g ≤ v-r*(u-t)-a*e/256+j+2*a*d)
    (opt : f ≤ g+z) :
    r*u ≤ j+32*a*d+2*z := by
  nlinarith [mul_le_mul_of_nonneg_right absorb e0,
    mul_le_mul_of_nonneg_right absorb d0, mul_nonneg a0 d0]

#print axioms spectral
#print axioms energy
#print axioms lowNorm
#print axioms perturb
#print axioms close
end LogLoss
