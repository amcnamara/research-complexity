import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Alternating

/-- On an upper-cell entry the negative reading at prescribed zero
is (u-z)-u, while v-z is the negative reading at prescribed one. -/
theorem upperSlack (u v z w : ℝ)
    (hx : z ≤ u) (hy : z ≤ v) :
    0 ≤ u-z ∧ 0 ≤ v-z ∧ (u-z)-u = -z ∧
    (w-u)-(v-z) = z-(u+v-w) := by
  exact ⟨sub_nonneg.mpr hx, sub_nonneg.mpr hy, by ring, by ring⟩

theorem truncated (m n C u v : ℝ)
    (hs : m-n ≤ u) (he : m+n-2*v ≤ C) :
    2*m-C ≤ u+2*v := by linarith

/-- The two larger one-sided bounds decrease from the indicated
starting sizes. -/
theorem geometricTail (n : ℕ) :
    (3:ℝ) + 2*(n+1:ℕ) ≤ (5:ℝ)/2 * 2^(n+1) := by
  induction n with
  | zero => norm_num
  | succ n ih =>
    rw [pow_succ]
    push_cast at *
    linarith [Nat.cast_nonneg (α := ℝ) n]

theorem tailTwo (n : ℕ) :
    (3:ℝ) + 2*(n+2:ℕ) ≤ (7:ℝ)/4 * 2^(n+2) := by
  induction n with
  | zero => norm_num
  | succ n ih =>
    rw [pow_succ]
    push_cast at *
    linarith [Nat.cast_nonneg (α := ℝ) n]

theorem tailThree (n : ℕ) :
    (3:ℝ) + 2*(n+3:ℕ) ≤ (9:ℝ)/8 * 2^(n+3) := by
  induction n with
  | zero => norm_num
  | succ n ih =>
    rw [pow_succ]
    push_cast at *
    linarith [Nat.cast_nonneg (α := ℝ) n]

/-- Summing the rank and geometric estimates. D is p*m^2. -/
theorem bound (N R H D B c : ℝ)
    (hn : D ≤ N) (hr : D/2 ≤ R) (hh : (2-c)*D ≤ H)
    (hp : 2*N + R + H ≤ 3*B/2) (hs : N ≤ B/2) :
    2*D ≤ B ∧ (3-2*c/3)*D ≤ B := by
  constructor <;> linarith

#print axioms upperSlack
#print axioms truncated
#print axioms geometricTail
#print axioms tailTwo
#print axioms tailThree
#print axioms bound

end Alternating
