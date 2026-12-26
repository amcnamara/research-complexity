import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

/-!
Finite inequalities used for the count comparison in converse.md.
The smooth path, response model and probabilistic hypotheses are external to these lemmas.
-/

namespace EarlyPartition
open Finset

variable {α β ι : Type*} [Fintype α] [Fintype β] [Fintype ι] [DecidableEq ι]

/-- Pushing a signed derivative and its positive reference through the same observation. -/
theorem observe (f : α → ι) (v p : α → ℝ) (hp : ∀ i, 0 < p i) :
    (∑ k, (∑ i with f i = k, v i) ^ 2 / (∑ i with f i = k, p i)) ≤
      ∑ i, v i ^ 2 / p i := by
  calc
    _ ≤ ∑ k, ∑ i with f i = k, v i ^ 2 / p i :=
      sum_le_sum fun _ _ => sq_sum_div_le_sum_sq_div _ v (fun i _ => hp i)
    _ = _ := Finset.sum_fiberwise univ f (fun i => v i ^ 2 / p i)

/-- Split a pool between the two deletions and observe only a function of the counts.
Instantiate f with addition, v and w with one-deletion differences in the two halves. -/
theorem twoDeletion (f : α × β → ι) (v p : α → ℝ) (w q : β → ℝ)
    (hp : ∀ i, 0 < p i) (hq : ∀ j, 0 < q j) :
    (∑ k, (∑ a with f a = k, v a.1 * w a.2) ^ 2 /
        (∑ a with f a = k, p a.1 * q a.2)) ≤
      (∑ i, v i ^ 2 / p i) * (∑ j, w j ^ 2 / q j) := by
  refine (observe f (fun a => v a.1 * w a.2) (fun a => p a.1 * q a.2)
    (fun a => mul_pos (hp a.1) (hq a.2))).trans_eq ?_
  rw [Fintype.sum_prod_type, sum_mul]
  apply sum_congr rfl
  intro i _
  rw [mul_sum]
  apply sum_congr rfl
  intro j _
  simp only [mul_pow, div_mul_div_comm]

/-- Local generating polynomial identity for D_i - D_l. -/
theorem anchor (z a b r : ℝ) :
    (z-1)*(1-b+b*z)*r - (z-1)*(1-a+a*z)*r =
      (b-a)*(z-1)^2*r := by ring

/-- Finite version of the predictable quota step. Each history charge is constant
on the observation fiber. The last hypothesis is the submartingale test on
each fiber, with the additive one already included on both sides. -/
theorem charge {τ : Type*} [Fintype τ]
    (history : τ → α → ι) (mass last : α → ℝ) (cost est : τ → ι → ℝ) (R : ℝ)
    (hm : ∀ i, 0 ≤ mass i) (hl : ∀ i, 0 ≤ last i) (hc : ∀ t k, 0 ≤ cost t k)
    (budget : ∀ i, ∑ t, cost t (history t i) ≤ R)
    (drift : ∀ t k, (∑ i with history t i = k, mass i * est t k) ≤
                     ∑ i with history t i = k, mass i * last i) :
    (∑ t, ∑ i, cost t (history t i) * (mass i * est t (history t i))) ≤
      R * ∑ i, mass i * last i := by
  calc
    _ ≤ ∑ t, ∑ i, cost t (history t i) * (mass i * last i) := by
      apply sum_le_sum
      intro t _
      rw [← Finset.sum_fiberwise univ (history t)
            (fun i => cost t (history t i) * (mass i * est t (history t i))),
          ← Finset.sum_fiberwise univ (history t)
            (fun i => cost t (history t i) * (mass i * last i))]
      apply sum_le_sum
      intro k _
      have h := mul_le_mul_of_nonneg_left (drift t k) (hc t k)
      rw [mul_sum, mul_sum] at h
      refine le_trans (le_of_eq ?_) (le_trans h (le_of_eq ?_))
      · apply sum_congr rfl
        intro i hi
        rw [(mem_filter.mp hi).2]
      · apply sum_congr rfl
        intro i hi
        rw [(mem_filter.mp hi).2]
    _ ≤ _ := by
      rw [sum_comm, mul_sum]
      apply sum_le_sum
      intro i _
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right (budget i) (mul_nonneg (hm i) (hl i))

#print axioms observe
#print axioms twoDeletion
#print axioms anchor
#print axioms charge
end EarlyPartition
