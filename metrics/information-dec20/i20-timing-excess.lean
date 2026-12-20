import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

open Finset
namespace TimingExcess

/-- Stability from a bipartition attaining the no-message score.
    A and B are squared response norms on the two groups. -/
theorem saturation (u a A B R : ℝ) (hu : 1/2 ≤ u)
    (hA : A ≤ 1) (hB : B ≤ 1) (control : 2*a ≤ u * (A+B))
    (reverse : R ≤ 2 - A - B) : R ≤ 4*(u-a) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hu)
    (show 0 ≤ 2 - A - B by linarith)]

/-- The squared norms of the backward discarded components telescope.
    Use the real inner product to include complex vectors by realification. -/
theorem gain {E ι : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (I : Finset ι) (forward backward : ι → E) (u a b L : ℝ)
    (loss : ∑ i ∈ I, ‖forward i‖ ^ 2 ≤ L)
    (rev : ∑ i ∈ I, ‖backward i‖ ^ 2 ≤ 4*(u-a))
    (expansion : b ≤ a + L +
      2 * ∑ i ∈ I, @inner ℝ E _ (forward i) (backward i)) :
    b ≤ u + 5*L := by
  have aux :
      ∑ i ∈ I, 2 * @inner ℝ E _ (forward i) (backward i) ≤
      ∑ i ∈ I, (4 * ‖forward i‖ ^ 2 + (1/4 : ℝ) * ‖backward i‖ ^ 2) := by
    apply sum_le_sum
    intro i _
    nlinarith [real_inner_le_norm (forward i) (backward i),
      sq_nonneg (4 * ‖forward i‖ - ‖backward i‖)]
  rw [← mul_sum, sum_add_distrib, ← mul_sum, ← mul_sum] at aux
  linarith

#print axioms saturation
#print axioms gain
end TimingExcess
