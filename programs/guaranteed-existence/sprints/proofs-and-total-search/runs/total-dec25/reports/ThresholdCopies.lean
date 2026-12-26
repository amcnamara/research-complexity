import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace ThresholdCopies

/-- The first hit branch consumes one success. A miss consumes just one trial. -/
theorem split (b : Bool) (bs : List Bool) (s : ℕ) :
    (if s+1 ≤ (b :: bs).count true then (1 : ℝ) else 0) =
      (if b then (1 : ℝ) else 0) * (if s ≤ bs.count true then 1 else 0) +
      (1 - (if b then (1 : ℝ) else 0)) * (if s+1 ≤ bs.count true then 1 else 0) := by
  cases b <;> simp

/-- Allow upper bounds rather than equalities for the cost of every subtree. -/
theorem envelope (w : ℕ → ℕ → ℝ) (B G : ℝ) (hb : 0 ≤ B) (hg : 1 ≤ G)
    (stop : ∀ d, w d 0 ≤ G ^ d)
    (empty : ∀ s, w 0 (s+1) ≤ 0)
    (branch : ∀ d s, w (d+1) (s+1) ≤ B * w d s + G * w d (s+1)) (d s : ℕ) :
    w d s ≤ (d.choose s : ℝ) * B ^ s * G ^ d := by
  have g : 0 ≤ G := by linarith
  induction d generalizing s with
  | zero =>
    cases s with
    | zero => simpa using stop 0
    | succ s => simpa using empty s
  | succ d ih =>
    cases s with
    | zero => simpa using stop (d+1)
    | succ s =>
      apply (branch d s).trans
      apply (add_le_add (mul_le_mul_of_nonneg_left (ih s) hb)
        (mul_le_mul_of_nonneg_left (ih (s+1)) g)).trans
      have ha : 0 ≤ B * ((d.choose s : ℝ) * B ^ s * G ^ d) := by positivity
      have h := mul_le_mul_of_nonneg_right hg ha
      rw [Nat.choose_succ_succ, Nat.cast_add, pow_succ, pow_succ]
      linarith only [h]

/-- A uniform estimate on the accumulated price of unmarked coordinates. -/
theorem tail (x : ℝ) (hx : 0 ≤ x) (d : ℕ) (small : (d : ℝ)*x ≤ 1/2) :
    (1+x)^d ≤ 2 := by
  have aux : (1+x)^d * (1 - (d : ℝ)*x) ≤ 1 := by
    clear small
    induction d with
    | zero => simp
    | succ d ih =>
      have h : 0 ≤ (1+x)^d * ((d : ℝ)+1) * x^2 := by positivity
      rw [pow_succ, Nat.cast_succ]
      linarith only [ih, h]
  have nz : 0 ≤ (1+x)^d := by positivity
  linarith only [aux, mul_le_mul_of_nonneg_left small nz]

end ThresholdCopies
