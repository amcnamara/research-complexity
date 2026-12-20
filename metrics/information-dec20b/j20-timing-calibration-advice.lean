import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace CalibrationAdvice

/-- True symmetric noise followed by the inverse with rounded strength u.
a and b can be any two test-function values. -/
theorem compose (q u a b : ℝ) :
    (1-q)*((1+u)*a-u*b)+q*((1+u)*b-u*a) =
      a + (q-(1-2*q)*u)*(b-a) := by ring

/-- Stochastically round g+t*s to the grid points g, g+s. -/
theorem rounded (g t s : ℝ) (hg : 0 ≤ g) (hs : 0 ≤ s) :
    (1-t)*g+t*(g+s) = g+t*s ∧
    (1-t)*(g-(g+t*s))^2 + t*((g+s)-(g+t*s))^2 ≤ s*(g+t*s) := by
  constructor
  · ring
  · nlinarith only [mul_nonneg hs hg, sq_nonneg (t*s)]

/-- A nonzero probability capped by one, paid in units of the true rate. -/
theorem support (q p s : ℝ) (hp : p ≤ 1) (hq : 0 ≤ q)
    (hs0 : 0 ≤ s) (hs : s ≤ 1/2) (h : (1-2*q)*s*p ≤ q) : s*p ≤ 2*q := by
  have e : s*p ≤ 1/2 := by
    nlinarith only [hs, mul_le_mul_of_nonneg_left hp hs0]
  nlinarith only [h, mul_le_mul_of_nonneg_left e hq]

/-- Finite orthogonality identity for one Laurent coefficient. -/
theorem diagonal {A Ω : Type*} [DecidableEq A]
    (masks : Finset A) (coins : Finset Ω)
    (p : Ω → ℝ) (e : A → Ω → ℝ) (w : A → ℝ)
    (h : ∀ a ∈ masks, ∀ b ∈ masks, a ≠ b →
       ∑ i ∈ coins, p i * e a i * e b i = 0) :
    ∑ i ∈ coins, p i * (∑ a ∈ masks, w a * e a i)^2 =
    ∑ a ∈ masks, (w a)^2 * ∑ i ∈ coins, p i * (e a i)^2 := by
  calc
    _ = ∑ i ∈ coins, ∑ a ∈ masks, ∑ b ∈ masks,
          w a * w b * (p i * e a i * e b i) := by
      refine sum_congr rfl (fun i _ => ?_)
      rw [sq, sum_mul_sum, mul_sum]
      refine sum_congr rfl (fun a _ => ?_)
      rw [mul_sum]
      exact sum_congr rfl (fun b _ => by ring)
    _ = _ := by
      rw [sum_comm]
      refine sum_congr rfl (fun a ha => ?_)
      rw [sum_comm, sum_eq_single_of_mem a ha]
      · rw [mul_sum]
        exact sum_congr rfl (fun i _ => by ring)
      · intro b hb hba
        rw [← mul_sum, h a ha b hb (Ne.symm hba), mul_zero]

/-- Finite coefficient count at one degree converts squared norm to
a squared absolute coefficient sum. -/
theorem width {P : Type*} (powers : Finset P) (z : P → ℝ) (k : ℕ)
    (hp : powers.card ≤ 2*k+1) :
    (∑ j ∈ powers, |z j|)^2 ≤ (2*(k:ℝ)+1)* ∑ j ∈ powers, (z j)^2 := by
  have h : (∑ j ∈ powers, |z j|)^2 ≤
      (powers.card : ℝ) * ∑ j ∈ powers, |z j|^2 := sq_sum_le_card_mul_sum_sq
  simp only [sq_abs] at h
  refine h.trans (mul_le_mul_of_nonneg_right ?_ (sum_nonneg (fun _ _ => sq_nonneg _)))
  exact_mod_cast hp

#print axioms compose
#print axioms rounded
#print axioms support
#print axioms diagonal
#print axioms width
end CalibrationAdvice
