import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.Ring.Nat

namespace PermutationMasks

open Finset

/-- The rank can be *any* natural-valued function. Minimizing the
    deletion-plus-rank cost enforces a lower bound on the number of
    labels surviving outside every cheaper sublist. -/
theorem trim {ι : Type} [DecidableEq ι] (A : Finset ι)
    (rank : Finset ι → ℕ) (L : ℕ) :
    ∃ T ⊆ A, (A \ T).card + L * rank T ≤ L * rank A ∧
      ∀ U ⊆ T, L * (rank T - rank U) ≤ (T \ U).card := by
  let cost (T : Finset ι) := (A \ T).card + L * rank T
  obtain ⟨T, hT, best⟩ := exists_min_image A.powerset cost
    ⟨A, mem_powerset.mpr (Subset.refl _)⟩
  have sub := mem_powerset.mp hT
  refine ⟨T, sub, ?_, ?_⟩
  · simpa [cost] using best A (mem_powerset.mpr (Subset.refl _))
  intro U u
  have ua := Subset.trans u sub
  have cmp := best U (mem_powerset.mpr ua)
  dsimp only [cost] at cmp
  have ut := card_le_card u
  have ta := card_le_card sub
  rw [card_sdiff sub, card_sdiff ua] at cmp
  rw [Nat.mul_sub, card_sdiff u]
  omega

/-- Loss in aligned span dimension. The numerical hypothesis is the
    original dimension compared with the cost of the deleted labels. -/
theorem columns_after_loss (p q s h surviving outside lost : ℕ)
    (rounding : q*s + lost ≤ q*p)
    (kept : q*p ≤ surviving + lost)
    (old : surviving ≤ q*h + outside) :
    q*(s-h) ≤ outside := by
  rw [Nat.mul_sub]
  omega

#print axioms trim
#print axioms columns_after_loss

end PermutationMasks
