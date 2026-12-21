import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FullRecord

/-- Factorization of a noisy sign bias when the hidden sign is averaged.
    Densities are relative to uniform. -/
theorem through (b l s : ℝ) :
    ((1+b)*(1+l*s)+(1-b)*(1-l*s))/2 = 1+b*l*s := by
  ring

/-- A single clean stop contribution, including both observation signs. -/
theorem prefix_mass (p u z v : ℝ) :
    ((1-p)/2*u + v + p/2*(u+z)) +
    ((1-p)/2*u + p/2*(u-z)) = u+v := by
  ring

/-- Uniform finite-difference envelope for the geometric rates. -/
theorem duration (a : ℝ) (ha : 0 ≤ a) (hb : a ≤ 1) (t : ℕ) :
    1-a^t ≤ (t : ℝ)*(1-a) := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [pow_succ, Nat.cast_succ]
    have h := pow_le_one₀ ha hb (n := t)
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hb)]

/-- Cleared phase derivative, with v=t²/n. -/
theorem phase (x y v : ℝ) :
    y*(1+v*x^2)-x*(1+v*y^2) = (y-x)*(1-v*x*y) := by
  ring

#print axioms through
#print axioms prefix_mass
#print axioms duration
#print axioms phase
end FullRecord
