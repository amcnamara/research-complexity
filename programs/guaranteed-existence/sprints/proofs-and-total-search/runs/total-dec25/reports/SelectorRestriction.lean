import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Int.Basic

namespace SelectorRestriction
open Finset

variable {α : Type*} [DecidableEq α]

/-- Evaluate the anchored increments g on one test which reads just K.
Consistency on intersections implies all increments outside K vanish. -/
theorem vanishing (D : Finset (Finset α)) (K : Finset α) (g : Finset α → ℤ)
    (down : ∀ J ∈ D, ∀ I, I ⊆ J → I ∈ D)
    (locality : ∀ J ∈ D, ∑ I ∈ J.powerset, g I = ∑ I ∈ (J ∩ K).powerset, g I)
    (J : Finset α) : J ∈ D → ¬ J ⊆ K → g J = 0 := by
  induction J using Finset.strongInductionOn with
  | _ J ih =>
    intro hJ hn
    have hs : (J ∩ K).powerset ⊆ J.powerset.erase J := by
      intro I hI
      have sub := mem_powerset.mp hI
      refine mem_erase.mpr ⟨?_, mem_powerset.mpr (sub.trans inter_subset_left)⟩
      intro he
      apply hn
      exact he ▸ (sub.trans inter_subset_right : I ⊆ K)
    have eq : ∑ I ∈ (J ∩ K).powerset, g I = ∑ I ∈ J.powerset.erase J, g I := by
      refine sum_subset hs ?_
      intro I hI outside
      obtain ⟨ne, sub⟩ := mem_erase.mp hI
      have inc := mem_powerset.mp sub
      apply ih I (Finset.ssubset_iff_subset_ne.mpr ⟨inc, ne⟩) (down J hJ I inc)
      intro hIK
      exact outside (mem_powerset.mpr (subset_inter inc hIK))
    have total := sum_erase_add J.powerset g (mem_powerset.mpr (Subset.refl J))
    rw [locality J hJ, eq] at total
    exact add_left_cancel (total.trans (add_zero _).symm)

/-- Summing the increments over the whole down-set recovers the prescribed
K-marginal, including the constant test when K is empty. -/
theorem recover (D : Finset (Finset α)) (K : Finset α) (g : Finset α → ℤ)
    (down : ∀ J ∈ D, ∀ I, I ⊆ J → I ∈ D)
    (locality : ∀ J ∈ D, ∑ I ∈ J.powerset, g I = ∑ I ∈ (J ∩ K).powerset, g I)
    (hK : K ∈ D) : ∑ I ∈ D, g I = ∑ I ∈ K.powerset, g I := by
  symm
  refine sum_subset (fun I h => down K hK I (mem_powerset.mp h)) ?_
  intro I hI hout
  exact vanishing D K g down locality I hI (fun h => hout (mem_powerset.mpr h))

#print axioms vanishing
#print axioms recover
end SelectorRestriction
