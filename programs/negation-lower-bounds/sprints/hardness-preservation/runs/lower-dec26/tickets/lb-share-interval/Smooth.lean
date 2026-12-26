import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ShapeControl

/-- The two component types retain their vertex count and independence
number when one more edge is used. -/
theorem trade (m n : ℤ) :
    2*(m-2)+4*(n+1) = 2*m+4*n ∧
    (m-2)+2*(n+1) = m+2*n ∧
    (m-2)+3*(n+1) = m+3*n+1 := by
  constructor
  · ring
  constructor <;> ring

/-- Product of the two adjacent-mass ratios after clearing denominators.
U is the central size, B the preceding one and A the following one. -/
theorem product_bound (m n U A B : ℝ)
    (next : (n+1)*A = 2*m*(m-1)*U)
    (prev : 2*(m+2)*(m+1)*B = n*U) :
    (n+1)*(m+1)*(m+2)*B*A = n*m*(m-1)*U^2 := by
  calc
    _ = (m+2)*(m+1)*B*((n+1)*A) := by ring
    _ = (2*(m+2)*(m+1)*B)*m*(m-1)*U := by rw [next]; ring
    _ = _ := by rw [prev]; ring

/-- Summed semiconcavity. Write f 0 = F(y-1), f 1 = F(y), so that
k steps from f 1 recover the secant comparison (43). With the reversed sequence
and one fewer step this gives the backward form used for (44). -/
theorem secant (f : ℕ → ℝ) (D : ℝ) (k : ℕ)
    (curv : ∀ n < k, f (n+2) - 2*f (n+1) + f n ≤ D) :
    f (k+1) - f 1 ≤ (k:ℝ)*(f 1-f 0) + k*(k+1:ℝ)*D/2 := by
  have bounds (j : ℕ) (hj : j ≤ k) :
      f (j+1) - f j ≤ f 1 - f 0 + (j:ℝ)*D ∧
      f (j+1) - f 1 ≤ (j:ℝ)*(f 1-f 0) + j*(j+1:ℝ)*D/2 := by
    induction j with
    | zero => simp
    | succ n ih =>
      obtain ⟨hi, hv⟩ := ih (Nat.le_of_succ_le hj)
      have hc := curv n hj
      have hn : f (n+2) - f (n+1) ≤ f 1 - f 0 + ((n:ℝ)+1)*D := by
        linarith
      push_cast
      exact ⟨hn, by linarith⟩
  exact (bounds k (le_refl _)).2

#print axioms trade
#print axioms product_bound
#print axioms secant

end ShapeControl
