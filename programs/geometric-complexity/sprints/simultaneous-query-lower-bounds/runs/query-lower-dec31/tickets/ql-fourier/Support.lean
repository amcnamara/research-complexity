import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Finite parts of the support obstruction. The existence of tags and
   the compactness and three-sign arguments are hand proofs. -/
namespace SignSupport
open Finset

/-- The triangular checks recover the entire affine table. -/
theorem affine_of_checks {ι : Type*} [DecidableEq ι] (z : Finset ι → ℝ)
    (checks : ∀ S : Finset ι, 2 ≤ S.card → ∃ i ∈ S,
      z S - z (S.erase i) - z {i} + z ∅ = 0) (S : Finset ι) :
    z S = z ∅ + ∑ i ∈ S, (z {i} - z ∅) := by
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    by_cases big : 2 ≤ S.card
    · obtain ⟨i, hi, h⟩ := checks S big
      rw [← Finset.sum_erase_add S (fun i => z {i} - z ∅) hi]
      linarith [ih (S.erase i) (Finset.erase_ssubset hi)]
    · by_cases empty : S.card = 0
      · simp [Finset.card_eq_zero.mp empty]
      · obtain ⟨i, rfl⟩ := Finset.card_eq_one.mp (show S.card = 1 by omega)
        simp

/-- With a half-support pair as projection, equality of the proposed
bound on a smaller support forces pointwise proportionality there.
N is the sample size, a is the mean square of the projection. -/
theorem forced {ι : Type*} (T : Finset ι) (F h : ι → ℝ) (N a : ℝ)
    (ha : 0 < a) (unit : ∑ i ∈ T, F i ^ 2 = N)
    (proj : ∑ i ∈ T, F i * h i = N * a)
    (pair : ∀ i ∈ T, h i ^ 2 ≤ 2 * a)
    (large : 2 * (T.card : ℝ) ≤ N * a) :
    N * a = 2 * (T.card : ℝ) ∧ ∀ i ∈ T, h i = a * F i := by
  have bound := Finset.sum_le_card_nsmul T (fun i => h i ^ 2) (2 * a) pair
  rw [nsmul_eq_mul] at bound
  have eq : ∑ i ∈ T, (h i - a * F i)^2 =
      (∑ i ∈ T, h i ^ 2) - N * a^2 := by
    calc
      _ = ∑ i ∈ T, (h i ^ 2 - 2 * a * (F i * h i) + a^2 * F i^2) := by
        apply Finset.sum_congr rfl
        intro i _
        ring
      _ = _ := by
        rw [Finset.sum_add_distrib, Finset.sum_sub_distrib,
            ← Finset.mul_sum, ← Finset.mul_sum, proj, unit]
        ring
  have pos : ∀ i ∈ T, 0 ≤ (h i - a * F i)^2 := fun i _ => sq_nonneg _
  have nonneg := Finset.sum_nonneg pos
  have zero : ∑ i ∈ T, (h i - a * F i)^2 = 0 := by
    linarith [mul_le_mul_of_nonneg_right large ha.le]
  refine ⟨?_, ?_⟩
  · apply le_antisymm _ large
    apply le_of_mul_le_mul_right _ ha
    linarith
  · intro i hi
    exact sub_eq_zero.mp (sq_eq_zero_iff.mp
      ((Finset.sum_eq_zero_iff_of_nonneg pos).mp zero i hi))

/-- On each row, agreeing with a multiple of the projected function
on half the row forces equality throughout that row. The tag lemma
gives this hypothesis for the limiting function. -/
theorem sharp {X Y : Type*} [Fintype Y] (T : Finset (X × Y))
    (F h : X × Y → ℝ) (N a : ℝ) (ha : 0 < a)
    (unit : ∑ i ∈ T, F i ^ 2 = N)
    (proj : ∑ i ∈ T, F i * h i = N * a)
    (pair : ∀ i ∈ T, h i ^ 2 ≤ 2 * a)
    (outside : ∀ i ∉ T, F i = 0)
    (row : ∀ (x : X) (E : Finset Y) (c : ℝ), Fintype.card Y ≤ 2 * E.card →
       (∀ y ∈ E, F (x,y) = c * h (x,y)) → ∀ y, F (x,y) = h (x,y))
    (small : 2 * (T.card : ℝ) < N) :
    N * a < 2 * (T.card : ℝ) := by
  classical
  by_contra! large
  obtain ⟨eq, he⟩ := forced T F h N a ha unit proj pair large
  have same : ∀ i, F i = h i := by
    rintro ⟨x,y⟩
    let p := fun v : Y => (x,v) ∈ T
    have split := Finset.filter_card_add_filter_neg_card_eq_card (s := univ) p
    rw [card_univ] at split
    by_cases inside : Fintype.card Y ≤ 2 * (univ.filter p).card
    · refine row x (univ.filter p) a⁻¹ inside ?_ y
      intro v hv
      rw [he (x,v) (mem_filter.mp hv).2, inv_mul_cancel_left₀ ha.ne']
    · refine row x (univ.filter (fun v => ¬ p v)) 0 (by omega) ?_ y
      intro v hv
      rw [outside (x,v) (mem_filter.mp hv).2, zero_mul]
  have hsum : ∑ i ∈ T, F i * h i = ∑ i ∈ T, F i^2 := by
    apply Finset.sum_congr rfl
    intro i _
    rw [same i, pow_two]
  linarith

#print axioms affine_of_checks
#print axioms forced
#print axioms sharp
end SignSupport
