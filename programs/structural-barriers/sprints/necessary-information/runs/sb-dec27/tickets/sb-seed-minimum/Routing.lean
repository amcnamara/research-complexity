import Contacts
import Refine

/-! Apply the disjointness test to the parity scan's output function.
Positions are already in grid coordinates, so the permutation is the identity. -/
namespace Minimum.Grid
open Finset RareTransition Critical
open scoped Classical
noncomputable section

variable {U K L : Type} [Field K] [Field L] [Fintype U] [Fintype K] [Fintype L]
  (A : Grid U K L)

theorem errors_require_companions (s : Seed K L) (R : Routing (Point U K L))
    (groups_eq : R.groups = A.groups s)
    (x i : Word (Point U K L)) (V : Word (Point U K L) → Bool)
    (bad : R.answer (Equiv.refl _) x i V ≠ (if x = i then V i else false)) :
    (diff x i).Nonempty ∧ A.Witness s (diff x i) := by
  have ne : x ≠ i := by
    intro h
    subst x
    simp [Routing.diagonal] at bad
  have pass : R.sameLeaf (Equiv.refl _) x i ∧
      (diff x i).image (Equiv.refl _) ⊆ R.groups.biUnion id := by
    by_contra h
    exact bad (by rw [Routing.answer,if_neg h,if_neg ne])
  obtain ⟨z,hz⟩ := Function.ne_iff.mp ne
  refine ⟨⟨z,mem_filter.mpr ⟨mem_univ _,hz⟩⟩,?_⟩
  intro w hw
  have hit : w ∈ (diff x i).image (Equiv.refl _) := mem_image.mpr ⟨w,hw,rfl⟩
  obtain ⟨G,hG,inG⟩ := mem_biUnion.mp (pass.2 hit)
  have par := congrArg Prod.snd (pass.1 G hG)
  have many := collision G (Equiv.refl _) x i par ⟨w,mem_inter.mpr ⟨hit,inG⟩⟩
  obtain ⟨v,hv,dif⟩ := exists_mem_ne many w
  obtain ⟨vin,vg⟩ := mem_inter.mp hv
  obtain ⟨a,ha,e⟩ := mem_image.mp vin
  change a = v at e
  subst a
  rw [groups_eq] at hG
  obtain ⟨j,hj,rfl⟩ := mem_image.mp hG
  exact ⟨j,hj,inG,v,ha,vg,dif.symm⟩

def errors (S : Finset (Seed K L)) (R : Seed K L → Routing (Point U K L))
    (x i : Word (Point U K L)) (V : Word (Point U K L) → Bool) :=
  S.filter fun s => (R s).answer (Equiv.refl _) x i V ≠ (if x = i then V i else false)

/-- This also permits a different first-chunk rule or redirection per seed. -/
theorem at_most_one (S : Finset (Seed K L)) (R : Seed K L → Routing (Point U K L))
    (layout : ∀ s ∈ S, (R s).groups = A.groups s)
    (x i : Word (Point U K L)) (V : Word (Point U K L) → Bool) :
    (errors S R x i V).card ≤ 1 := by
  refine card_le_one.mpr ?_
  intro s hs t ht
  obtain ⟨sm,sb⟩ := mem_filter.mp hs
  obtain ⟨tm,tb⟩ := mem_filter.mp ht
  obtain ⟨pos,sw⟩ := A.errors_require_companions s (R s) (layout s sm) x i V sb
  exact unique pos sw (A.errors_require_companions t (R t) (layout t tm) x i V tb).2

#print axioms errors_require_companions
#print axioms at_most_one
end
end Minimum.Grid
