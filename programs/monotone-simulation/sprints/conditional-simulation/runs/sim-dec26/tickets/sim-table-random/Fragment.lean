import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace RandomMask
open Finset
variable {α : Type} [DecidableEq α]

/-- With Z=W∪F, the minimal residual F is inside *every* supported
    member contained in Z. The mask is recovered by deleting F from Z. -/
theorem decode (H : Finset (Finset α)) (X W F Y : Finset α)
    (sub : F ⊆ X) (apart : Disjoint W F)
    (minimal : ∀ A ∈ H, A \ W ⊆ X → F.card ≤ (A \ W).card)
    (mem : Y ∈ H) (inside : Y ⊆ W ∪ F) :
    F ⊆ Y ∧ (W ∪ F) \ F = W := by
  have keep : Y \ W ⊆ F := by
    intro i hi
    obtain ⟨inY, out⟩ := mem_sdiff.mp hi
    exact (mem_union.mp (inside inY)).resolve_left out
  have eq := eq_of_subset_of_card_le keep (minimal Y mem (keep.trans sub))
  refine ⟨eq ▸ (sdiff_subset : Y \ W ⊆ Y), ?_⟩
  ext i
  constructor
  · intro h
    obtain ⟨loc, miss⟩ := mem_sdiff.mp h
    exact (mem_union.mp loc).resolve_right miss
  · intro h
    exact mem_sdiff.mpr ⟨mem_union_left _ h, disjoint_left.mp apart h⟩

/-- Pushing an absolute, possibly deficient mass to subsets cannot
    increase any cylinder mass, even if some samples are dropped. -/
theorem thinning {β : Type} (A D : Finset β) (μ : β → ℝ) (X F : β → Finset α)
    (nonneg : ∀ x, 0 ≤ μ x) (retain : D ⊆ A) (sub : ∀ x ∈ D, F x ⊆ X x)
    (I : Finset α) :
    ∑ x ∈ D.filter (fun x => I ⊆ F x), μ x ≤ ∑ x ∈ A.filter (fun x => I ⊆ X x), μ x := by
  apply sum_le_sum_of_subset_of_nonneg
  · intro x hx
    obtain ⟨hd, hi⟩ := mem_filter.mp hx
    exact mem_filter.mpr ⟨retain hd, hi.trans (sub x hd)⟩
  · exact fun x _ _ => nonneg x

/-- One successful halving divides the exponential potential by two.
    Failure keeps the previous state and potential. -/
theorem retry (lost P : ℝ) (mass : 0 ≤ P) (bound : lost ≤ 1/2) :
    lost * P + (1-lost) * (P/2) ≤ (3/4)*P := by
  nlinarith [mul_le_mul_of_nonneg_right bound mass]

#print axioms decode
#print axioms thinning
#print axioms retry
end RandomMask
