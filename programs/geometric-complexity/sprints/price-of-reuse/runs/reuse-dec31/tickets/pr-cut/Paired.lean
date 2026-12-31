import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairedReadout

/-- An opposite near-singular perturbation cancels inside the pair. -/
theorem halves (w d u t : ℝ) :
    (w/2)*(t*d+u)+(w/2)*(t*d-u)=w*(t*d) := by ring

/-- If only the vector sum matters, charging the total lengths squared
per position is no more expensive than the original weighted cost. -/
theorem lengths {ι : Type} (s : Finset ι) (η d : ι → ℝ) :
    (∑ i ∈ s, |η i| * d i)^2 ≤
      ∑ i ∈ s, η i ^ 2 * (∑ j ∈ s, d j ^ 2) := by
  rw [← Finset.sum_mul]
  simpa [sq_abs] using Finset.sum_mul_sq_le_sq_mul_sq s (fun i => |η i|) d

/-- Off-H vectors and the common correction are orthogonal to the
residual. Sum the remaining correlations only on the retained edges. -/
theorem retained {ι : Type} (s : Finset ι) (g length : ι → ℝ) (C signal : ℝ)
    (read : signal ≤ ∑ i ∈ s, g i)
    (incoherent : ∀ i ∈ s, g i ≤ C*length i) :
    signal ≤ C*(∑ i ∈ s, length i) := by
  rw [Finset.mul_sum]
  exact read.trans (Finset.sum_le_sum incoherent)

/-- Allocate one quarter of k each to initial helpers and the
exceptions. Every added group consumes at most h positions. -/
theorem budget (k h helpers bad added : ℕ) (a : 4*helpers ≤ k)
    (b : 4*(bad*h) ≤ k) (c : 2*(added*h) < k) :
    helpers + bad*h + added*h < k := by omega

#print axioms halves
#print axioms lengths
#print axioms retained
#print axioms budget
end PairedReadout
