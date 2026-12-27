import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Three implications for the product argument and the path pruning.
   They are independent of a representation for the affine query trees. -/
open Finset Real

namespace WidthProduct

/-- The ambient deficit of the box controls the sum of marginal losses. -/
theorem box {ι : Type*} (I : Finset ι) (p : ι → ℝ) (L : ℝ)
    (hp : ∀ i ∈ I, 0 < p i)
    (big : Real.exp (-L) ≤ ∏ i ∈ I, p i) :
    ∑ i ∈ I, (1 - p i) ≤ L := by
  have hh := Real.log_le_log (Real.exp_pos _) big
  rw [Real.log_exp, Real.log_prod I p (fun i hi => (hp i hi).ne')] at hh
  have hsum : ∑ i ∈ I, (1 - p i) ≤ ∑ i ∈ I, -Real.log (p i) := by
    apply sum_le_sum
    intro i hi
    linarith [Real.log_le_sub_one_of_pos (hp i hi)]
  rw [sum_neg_distrib] at hsum
  linarith

/-- A planted equality leaves at least one feasible point if the individual
failure probabilities sum to less than one. No independence is used. -/
theorem inside {ι Ω : Type*} (I : Finset ι) (samples : Finset Ω)
    (mass : Ω → ℝ) (bad : ι → Ω → Prop) [∀ i x, Decidable (bad i x)]
    (loss : ι → ℝ) (hn : ∑ x ∈ samples, mass x = 1)
    (hp : ∀ x ∈ samples, 0 ≤ mass x)
    (hm : ∀ i ∈ I, ∑ x ∈ samples, (if bad i x then mass x else 0) ≤ loss i)
    (small : ∑ i ∈ I, loss i < 1) :
    ∃ x ∈ samples, ∀ i ∈ I, ¬bad i x := by
  by_contra! h
  have hsum : ∑ x ∈ samples, mass x ≤
      ∑ x ∈ samples, ∑ i ∈ I, (if bad i x then mass x else 0) := by
    apply sum_le_sum
    intro x hx
    obtain ⟨j, hj, yes⟩ := h x hx
    have hnonneg : ∀ i ∈ I, 0 ≤ (if bad i x then mass x else 0) := by
      intro i _
      split
      · exact hp x hx
      · exact le_rfl
    have lone := single_le_sum hnonneg hj
    rw [if_pos yes] at lone
    exact lone
  rw [hn, sum_comm] at hsum
  exact (not_le_of_gt small) (hsum.trans (sum_le_sum hm))

/-- In a pruned tree every continuing node has a distinct descendant
in the minority set at the given level. -/
theorem continuing {Node Leaf : Type*} (nodes : Finset Node)
    (minority : Finset Leaf) (choose : Node → Leaf)
    (hits : ∀ i ∈ nodes, choose i ∈ minority)
    (sep : Set.InjOn choose ↑nodes) :
    nodes.card ≤ minority.card := by
  classical
  rw [← card_image_of_injOn sep]
  exact card_le_card (by
    intro x hx
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hx
    exact hits i hi)

#print axioms box
#print axioms inside
#print axioms continuing
end WidthProduct
