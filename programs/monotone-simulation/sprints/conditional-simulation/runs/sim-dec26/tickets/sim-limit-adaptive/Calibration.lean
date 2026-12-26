import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Calibration

/-- Swapping the two counts and the direction of the tie decision
    pairs every accepting outcome with a rejecting outcome. -/
theorem balance (t u : ℕ) : (t ≤ u) ↔ ¬ (u < t) := by omega

/-- Bin t is [a+(t-1)*b,a+t*b), truncated at zero.
    In the top bin the right endpoint is a formal extra cut. -/
def bin (a b x t : ℕ) : Prop :=
  (0 < t → a+t*b ≤ x+b) ∧ x < a+t*b

/-- A boundary at Z+1 is either the next or previous rank queried by
    the comparator. Only the two bins adjacent to the boundary occur. -/
theorem adjacent (a b x z t k : ℕ) (member : bin a b x t)
    (cut : a+k*b = z+1) (left : z < x+b) (right : x < z+b) :
    t = k ∨ t = k+1 := by
  unfold bin at member
  by_cases lo : t < k
  · have h := Nat.mul_le_mul_right b (show t+1 ≤ k from lo)
    rw [Nat.add_mul, Nat.one_mul] at h
    omega
  by_cases hi : k+1 < t
  · have h := Nat.mul_le_mul_right b (show k+2 ≤ t by omega)
    rw [Nat.add_mul, Nat.two_mul] at h
    have := member.1 (by omega)
    omega
  omega

/-- For a sample transition k to k+1 one mode drops and the other
    does not when the synthetic count remains in either adjacent bin. -/
theorem oneMode (k u : ℕ) (near : u = k ∨ u = k+1) :
    ((k ≤ u ∧ ¬ (k+1 ≤ u)) ↔ ¬ (k < u ∧ ¬ (k+1 < u))) := by omega

/-- Clip either immediately before or immediately after a weight cut.
    Values are the labels inside the chosen interval and unchanged outside. -/
def clipped (w L D : ℕ) (label : Prop) (before : Bool) : Prop :=
  if before then (L ≤ w ∨ (L ≤ w+D ∧ label))
  else (L+D ≤ w ∨ (L ≤ w ∧ label))

theorem gain (w L D : ℕ) (yes : Prop) (h : yes) :
    (clipped w L D yes false ↔ L ≤ w) ∧
    (clipped w L D yes true ↔ L ≤ w ∨ (w < L ∧ L ≤ w+D)) := by
  simp [clipped, h]
  omega

theorem loss (w L D : ℕ) (yes : Prop) (h : ¬yes) :
    (clipped w L D yes true ↔ L ≤ w) ∧
    (clipped w L D yes false ↔ L ≤ w ∧ ¬(L ≤ w ∧ w < L+D)) := by
  simp [clipped, h]
  omega

/-- Every increasing additive correction for a draw owes a full
    unit on a downward edge, even if it has unrestricted complexity. -/
theorem owes (a b : ℝ) (positive : 1+a ≤ 0+b) : 1 ≤ b-a := by linarith

#print axioms balance
#print axioms adjacent
#print axioms oneMode
#print axioms gain
#print axioms loss
#print axioms owes

end Calibration
