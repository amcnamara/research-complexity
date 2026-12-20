import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GramScales

/-- Truncated geometric average, with the last level carrying all residual mass. -/
noncomputable def smooth (f : ℕ → ℝ) : ℕ → ℝ
  | 0 => f 0
  | n + 1 => f 0 / 2 + smooth (fun j => f (j+1)) n / 2

/-- A two-scale cancellation valid for every spectral cutoff trace sequence. -/
theorem cancel (f : ℕ → ℝ) (n : ℕ) :
    smooth f n - smooth (fun j => f (j+1)) n / 2 =
    f 0 / 2 + (1/2:ℝ)^(n+1) * (f n - f (n+1)) := by
  induction n generalizing f with
  | zero => simp only [smooth]; ring
  | succ n ih =>
    have h := ih (fun j => f (j+1))
    rw [smooth, smooth, pow_succ _ (n+1)]
    linarith

/-- One step of the projected walk. a is the free-coordinate price, z the
current deficit, u the step time, c the frozen allowance and r the lost rank.
g is the conditional quadratic score gain. -/
theorem step (z z' u c r g a t : ℝ)
    (time : 0 ≤ u) (price : z-c ≤ a)
    (gain : u*a-u*t*r ≤ g)
    (lower : u*(a-t*r) ≤ z-z') (upper : z-z' ≤ u*a) :
    z' ≤ (1-u)*z + u*(c+t*r) ∧ z-z'-u*t*r ≤ g := by
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left price time]
  · linarith

/-- The finite deficit recursion unrolled without a step-count loss. -/
theorem deficit (d : ℕ → ℝ) (u c : ℝ) (hu : u ≤ 1)
    (hd : ∀ i, d (i+1) ≤ (1-u)*d i + u*c) (n : ℕ) :
    d n ≤ (1-u)^n * (d 0 - c) + c := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ]
    nlinarith [hd n, mul_le_mul_of_nonneg_left ih (sub_nonneg.mpr hu)]

#print axioms cancel
#print axioms step
#print axioms deficit
end GramScales
