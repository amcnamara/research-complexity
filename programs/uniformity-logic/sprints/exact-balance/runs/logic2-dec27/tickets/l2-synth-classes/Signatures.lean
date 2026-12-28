import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Powerset

/- Assouad's dual bound for a finite indexed list, followed by the
   Sauer-Shelah count. Repeated sets are allowed. -/
namespace ClassSampler
open Finset
variable {ι X : Type*} [Fintype ι] [DecidableEq ι] [Fintype X] [DecidableEq X]
    (A : ι → Finset X)

def labels (x : X) : Finset ι := univ.filter fun i => x ∈ A i
def patterns : Finset (Finset ι) := univ.image (labels A)

theorem transpose {m : ℕ} (s : Finset ι) (hs : (patterns A).Shatters s)
    (big : 2^m ≤ s.card) : m ≤ (univ.image A).vcDim := by
  have size : Fintype.card (Finset (Fin m)) ≤ Fintype.card s := by
    simpa [Fintype.card_finset] using big
  obtain ⟨code⟩ := Function.Embedding.nonempty_of_card_le size
  have rows (j : Fin m) : ∃ x : X, ∀ t : Finset (Fin m), x ∈ A (code t).val ↔ j ∈ t := by
    let column := fun i : ι => ∃ t : Finset (Fin m), (code t).val = i ∧ j ∈ t
    classical
    obtain ⟨u, hu, eq⟩ := hs (filter_subset column s)
    obtain ⟨x, _, rfl⟩ := mem_image.mp hu
    refine ⟨x, fun t => ?_⟩
    have a : (code t).val ∈ s ∩ labels A x ↔ (code t).val ∈ s.filter column := by
      rw [eq]
    simp only [mem_inter, labels, mem_filter, mem_univ, and_true, true_and, (code t).property] at a
    rw [a]
    constructor
    · rintro ⟨t', h, ht'⟩
      have e : t' = t := code.injective (Subtype.ext h)
      rwa [← e]
    · exact fun hj => ⟨t, rfl, hj⟩
  choose point hp using rows
  have inj : Function.Injective point := by
    intro i j h
    have eq := (hp i {i}).mpr (mem_singleton_self i)
    rw [h, hp] at eq
    exact (mem_singleton.mp eq).symm
  have sh : (univ.image A).Shatters (univ.image point) := by
    intro t ht
    let U := univ.filter fun j => point j ∈ t
    refine ⟨A (code U).val, mem_image_of_mem _ (mem_univ _), ?_⟩
    ext x
    constructor
    · intro hx
      obtain ⟨hx, ha⟩ := mem_inter.mp hx
      obtain ⟨j, _, rfl⟩ := mem_image.mp hx
      exact (mem_filter.mp ((hp j U).mp ha)).2
    · intro hx
      have h := ht hx
      obtain ⟨j, _, rfl⟩ := mem_image.mp h
      exact mem_inter.mpr ⟨mem_image_of_mem _ (mem_univ j),
        (hp j U).mpr (mem_filter.mpr ⟨mem_univ _, hx⟩)⟩
  simpa [card_image_of_injective _ inj] using sh.card_le_vcDim

theorem dimension (d : ℕ) (hd : (univ.image A).vcDim ≤ d) :
    (patterns A).vcDim < 2^(d+1) := by
  have pos : 0 < 2^(d+1) := Nat.pow_pos (by decide)
  rw [vcDim, Finset.sup_lt_iff pos]
  intro s hs
  apply lt_of_not_ge
  intro large
  exact (Nat.not_succ_le_self d) ((transpose A s (mem_shatterer.mp hs) large).trans hd)

theorem count :
    (patterns A).card ≤ ∑ k ∈ Iic (patterns A).vcDim, (Fintype.card ι).choose k :=
  (card_le_card_shatterer (patterns A)).trans card_shatterer_le_sum_vcDim

#print axioms transpose
#print axioms dimension
#print axioms count
end ClassSampler
