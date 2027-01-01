import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Charges for label permutations in the fixed mixture family. -/
namespace MixtureTransport
open Finset

/-- The exceptional support is paid whenever one tag margin is small. -/
theorem gap (u l base guard branch refund : ℝ)
    (hu : 0 < u) (lo : base + 29*u - l ≤ guard)
    (hi : branch ≤ base + 6*u) (cap : refund ≤ 14*u) (small : 2*l ≤ 7*u) :
    branch < guard ∧ base + refund ≤ guard := by
  constructor <;> linarith

theorem interiorGap (u l base guard : ℝ)
    (hu : 0 < u) (hi : guard ≤ base + 35*u - l) (large : 40*u < l) :
    guard < base := by linarith

/-- At a coordinate, either the provisional bits agree or the sum of
their distances is at least half. No sign assumption on the two losses. -/
theorem fractional (B D v w x provisional : ℝ)
    (b : 0 ≤ B) (d : 0 ≤ D) (slack : 0 ≤ v - w + 3 * B * D)
    (lx : -B ≤ x) (ux : provisional ≤ B)
    (matchOrFar : x = provisional ∨ 1 ≤ 2*D) :
    0 ≤ v - w + x - provisional + 7 * B * D := by
  rcases matchOrFar with eq | far
  · linarith [mul_nonneg b d]
  · linarith [mul_le_mul_of_nonneg_left far b]

/-- Compensate a negative coefficient by the complementary distance. -/
theorem refundOne (p d : ℝ) (d0 : 0 ≤ d) (d1 : d ≤ 1) :
    0 ≤ max p 0 * d ∧ 0 ≤ max (-p) 0 * (1-d) ∧
    max p 0 * d + max (-p) 0 * (1-d) = p*d + max (-p) 0 := by
  refine ⟨mul_nonneg (le_max_right _ _) d0,
    mul_nonneg (le_max_right _ _) (sub_nonneg.mpr d1), ?_⟩
  rcases le_total p 0 with h | h
  · rw [max_eq_right h, max_eq_left (neg_nonneg.mpr h)]
    ring
  · rw [max_eq_left h, max_eq_right (neg_nonpos.mpr h)]
    ring

/-- Given the two balance identities, the price of every column is
the sum of the proposed charges. The index lists need not have equal size. -/
theorem joint {I J : Type*} [Fintype I] [Fintype J]
    (p d e : I → ℝ) (raw extra : J → ℝ) (H base loss score smaller : ℝ)
    (d0 : ∀ i, 0 ≤ d i) (d1 : ∀ i, d i ≤ 1)
    (balance : ∑ j, extra j = ∑ i, e i * d i)
    (change : smaller + (∑ j, raw j) + (∑ i, p i * d i) = loss + base - score) :
    smaller + (∑ j, (raw j + extra j)) +
      (∑ i, (max (p i - e i) 0 * d i + max (-(p i - e i)) 0 * (1 - d i))) +
      (H - base - ∑ i, max (-(p i - e i)) 0) = loss + H - score := by
  have refund :
      (∑ i, (max (p i - e i) 0 * d i + max (-(p i - e i)) 0 * (1 - d i))) =
      ∑ i, ((p i * d i - e i * d i) + max (-(p i - e i)) 0) := by
    apply sum_congr rfl
    intro i _
    rw [(refundOne _ _ (d0 i) (d1 i)).2.2, sub_mul]
  rw [refund, sum_add_distrib, balance, sum_add_distrib, sum_sub_distrib]
  linarith

#print axioms gap
#print axioms interiorGap
#print axioms fractional
#print axioms refundOne
#print axioms joint
end MixtureTransport
