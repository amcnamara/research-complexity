import Mathlib.Analysis.Convex.Jensen
import Mathlib.Analysis.Convex.Mul
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RealMinor
open Finset

/-- The same row must work against every independently sampled column. -/
theorem common {ι : Type*} (s : Finset ι) (p a : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (ha : ∀ i ∈ s, 0 ≤ a i)
    (one : ∑ i ∈ s, p i = 1) (t : ℕ) :
    (∑ i ∈ s, p i * a i)^(t+1) ≤ ∑ i ∈ s, p i * (a i)^(t+1) := by
  simpa only [smul_eq_mul] using
    (convexOn_pow (𝕜 := ℝ) (t+1)).map_sum_le (p := a) hp one ha

/-- Subtracting the anchor removes any nonlinear row score. -/
theorem anchor {ι : Type*} (s : Finset ι) (x y z : ι → ℝ) (f g h : ℝ)
    (hy : (∑ i ∈ s, x i * y i)+f+g=0)
    (hz : (∑ i ∈ s, x i * z i)+f+h=0) :
    (∑ i ∈ s, x i * (y i-z i)) = h-g := by
  simp_rw [mul_sub, sum_sub_distrib]
  linarith

/-- Summed costs for first failure of a rank increment in one block.
    Here u is the density inflation times 2 to the minus block size. -/
theorem firstFailure (t : ℕ) (u : ℝ) (hu : 0 ≤ u) :
    (∑ i ∈ range t, u * 2^i) ≤ u * 2^t := by
  induction t with
  | zero => simpa using hu
  | succ t ih =>
    rw [sum_range_succ, pow_succ]
    linarith

#print axioms common
#print axioms anchor
#print axioms firstFailure
end RealMinor
