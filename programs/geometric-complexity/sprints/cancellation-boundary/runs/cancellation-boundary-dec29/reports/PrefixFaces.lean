import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Scalar parts of the permutation-face argument.
   Positions in the two lists are zero based. -/
namespace PrefixFaces
open Finset

theorem odds (n : ℕ) :
    (∑ i ∈ range n, (2 * (i:ℝ) + 1)) = (n:ℝ)^2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih, Nat.cast_succ]
    ring

/-- A sorted list of chosen ranks has no positive gain. Equality
    characterizes the initial segment position by position. -/
theorem gap (a : ℕ → ℕ) (n : ℕ) (ha : ∀ i < n, i ≤ a i) :
    (n:ℝ)^2 ≤ ∑ i ∈ range n, (2 * (a i:ℝ) + 1) ∧
    ((n:ℝ)^2 = ∑ i ∈ range n, (2 * (a i:ℝ) + 1) ↔
      ∀ i < n, a i = i) := by
  induction n with
  | zero => simp
  | succ n ih =>
    obtain ⟨le, iff⟩ := ih (fun i hi => ha i (Nat.lt_succ_of_lt hi))
    have hn : (n:ℝ) ≤ a n := Nat.cast_le.mpr (ha n n.lt_succ_self)
    rw [sum_range_succ, Nat.cast_succ]
    refine ⟨by nlinarith, ?_, ?_⟩
    · intro eq i hi
      rcases Nat.eq_or_lt_of_le (Nat.le_of_lt_succ hi) with h | h
      · subst i
        apply (@Nat.cast_injective ℝ _ _)
        nlinarith
      · exact iff.mp (by nlinarith) i h
    · intro hs
      rw [hs n n.lt_succ_self, ← iff.mpr (fun i hi => hs i (Nat.lt_succ_of_lt hi))]
      ring

/-- A one-step extrapolation across a strict gap cannot be affine
    at three probes all accurate to e. The interpolation weights
    are (r,1)/(r+1) at the middle probe. -/
theorem excursion {r e a b c : ℝ} (hr : 0 ≤ r) (ha : a ≤ e)
    (hfar : (2 * r + 1) * e < c)
    (hbot : -e ≤ b) (hmid : (r+1)*a = r*b + c) : False := by
  nlinarith [mul_nonneg hr (sub_nonneg.mpr ha), mul_nonneg hr (show 0 ≤ b + e by linarith)]

end PrefixFaces
