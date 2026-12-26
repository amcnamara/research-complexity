import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union

/- Two deterministic parts of the sampling argument, for an arbitrary
   indexed collection of inputs and a monotone set-valued query. -/
namespace Pool

open Finset

variable {α ι : Type} [DecidableEq α] [DecidableEq ι]
variable {n : ℕ} {Y : Finset α → Finset α} {x d : ι → Finset α}

def others (S : Finset ι) (d : ι → Finset α) (i : ι) :=
  (S.erase i).biUnion d

omit [DecidableEq ι] in
theorem activation (S : Finset ι) (mono : ∀ a b, a ⊆ b → Y a ⊆ Y b)
    (new : ∀ i, d i ⊆ Y (x i) \ x i) :
    S.biUnion d ⊆ Y (S.biUnion x) := by
  intro e he
  obtain ⟨i,hi,hdi⟩ := mem_biUnion.mp he
  have sub : x i ⊆ S.biUnion x := fun f hf => mem_biUnion.mpr ⟨i,hi,hf⟩
  exact mono _ _ sub (mem_sdiff.mp (new i hdi)).1

/-- The overlap is charged only to other samples, allowing independence
    from the individual input when taking expectations. -/
theorem sample (S : Finset ι) (mono : ∀ a b, a ⊆ b → Y a ⊆ Y b)
    (budget : ∀ a, (Y a \ a).card ≤ n)
    (new : ∀ i, d i ⊆ Y (x i) \ x i) :
    (S.biUnion d).card ≤ n + ∑ i ∈ S, (x i ∩ others S d i).card := by
  let z := S.biUnion x
  let cuts := fun i => x i ∩ others S d i
  have sub : S.biUnion d ⊆ (Y z \ z) ∪ S.biUnion cuts := by
    intro e he
    by_cases hz : e ∈ z
    · obtain ⟨i,hi,xi⟩ := mem_biUnion.mp hz
      obtain ⟨j,hj,dj⟩ := mem_biUnion.mp he
      have ne : j ≠ i := by
        intro eq
        subst j
        exact (mem_sdiff.mp (new i dj)).2 xi
      exact mem_union_right _ (mem_biUnion.mpr ⟨i,hi,mem_inter.mpr
        ⟨xi,mem_biUnion.mpr ⟨j,mem_erase.mpr ⟨ne,hj⟩,dj⟩⟩⟩)
    · exact mem_union_left _ (mem_sdiff.mpr ⟨activation S mono new he,hz⟩)
  exact (card_le_card sub).trans ((card_union_le _ _).trans
    (Nat.add_le_add (budget z) card_biUnion_le))

omit [DecidableEq ι] in
/-- All members of a class have the same hits H and same residual J.
    The resulting pool takes no more space than the pointwise allowance. -/
theorem fixed (S : Finset ι) (mono : ∀ a b, a ⊆ b → Y a ⊆ Y b)
    (budget : ∀ a, (Y a \ a).card ≤ n)
    (new : ∀ i, d i ⊆ Y (x i) \ x i)
    (E H J : Finset α)
    (hits : ∀ i ∈ S, x i ∩ E = H)
    (rest : ∀ i ∈ S, d i \ E = J) :
    (S.biUnion d).card ≤ n := by
  apply le_trans _ (budget (S.biUnion x))
  apply card_le_card
  intro e he
  refine mem_sdiff.mpr ⟨activation S mono new he, ?_⟩
  intro hx
  obtain ⟨i,hi,di⟩ := mem_biUnion.mp he
  obtain ⟨j,hj,xj⟩ := mem_biUnion.mp hx
  by_cases h : e ∈ E
  · have hh := mem_inter.mpr ⟨xj,h⟩
    rw [hits j hj, ← hits i hi] at hh
    exact (mem_sdiff.mp (new i di)).2 (mem_inter.mp hh).1
  · have hr := mem_sdiff.mpr ⟨di,h⟩
    rw [rest i hi, ← rest j hj] at hr
    exact (mem_sdiff.mp (new j (mem_sdiff.mp hr).1)).2 xj

#print axioms sample
#print axioms fixed

end Pool
