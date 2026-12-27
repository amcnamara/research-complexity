import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/- The grouping step in upper.md and the least-degree test for squarefree products. -/
namespace ReadOnceProduct

variable {I J X C R : Type}

def Agree (f : I → X) (g : J → X) (a : I → C) (b : J → C) : Prop :=
  ∀ c x, (∃ i, a i = c ∧ f i = x) ↔ (∃ j, b j = c ∧ g j = x)

theorem global_of_local {f : I → X} {g : J → X} {a : I → C} {b : J → C}
    (h : Agree f g a b) : Set.range f = Set.range g := by
  ext x
  constructor
  · rintro ⟨i, rfl⟩
    obtain ⟨j, _, hj⟩ := (h (a i) (f i)).mp ⟨i, rfl, rfl⟩
    exact ⟨j, hj⟩
  · rintro ⟨j, rfl⟩
    obtain ⟨i, _, hi⟩ := (h (b j) (g j)).mpr ⟨j, rfl, rfl⟩
    exact ⟨i, hi⟩

theorem unique_group {f : I → X} {g : J → X} (hf : Function.Injective f)
    (he : Set.range f = Set.range g) (a : I → C) : ∃! b, Agree f g a b := by
  have hm : ∀ j, ∃ i, f i = g j := by
    intro j
    exact (show g j ∈ Set.range f from he.symm ▸ Set.mem_range_self j)
  choose mate hm' using hm
  refine ⟨fun j => a (mate j), ?_, ?_⟩
  · intro c x
    constructor
    · rintro ⟨i, hi, rfl⟩
      have hx : f i ∈ Set.range g := he ▸ Set.mem_range_self i
      obtain ⟨j, hj⟩ := hx
      exact ⟨j, (congrArg a (hf ((hm' j).trans hj))).trans hi, hj⟩
    · rintro ⟨j, hj, rfl⟩
      exact ⟨mate j, hj, hm' j⟩
  · intro b hb
    funext j
    obtain ⟨i, hi, hx⟩ := (hb (b j) (g j)).mpr ⟨j, rfl, rfl⟩
    exact hi.symm.trans (congrArg a (hf (hx.trans (hm' j).symm)))

open scoped Classical in
theorem group_sum [Fintype J] [Fintype C] [AddCommMonoid R]
    {f : I → X} (g : J → X) (hf : Function.Injective f) (a : I → C) (w : R) :
    (∑ b : J → C, if Agree f g a b then w else 0) =
      if Set.range f = Set.range g then w else 0 := by
  classical
  by_cases he : Set.range f = Set.range g
  · obtain ⟨b, hb, hu⟩ := unique_group hf he a
    rw [if_pos he, Finset.sum_eq_single b]
    · exact if_pos hb
    · exact fun c _ hc => if_neg fun h => hc (hu c h)
    · simp
  · rw [if_neg he]
    exact Finset.sum_eq_zero fun _ _ => if_neg fun h => he (global_of_local h)

theorem least_degree [DecidableEq X] (s t : Finset X) {k : ℕ}
    (hs : s.card = k) (ht : t.card = k) :
    (s ∪ t).card = k ↔ s = t := by
  constructor
  · intro h
    have hu : s = s ∪ t := Finset.eq_of_subset_of_card_le Finset.subset_union_left
      (by rw [h, hs])
    have hv : t = s ∪ t := Finset.eq_of_subset_of_card_le Finset.subset_union_right
      (by rw [h, ht])
    exact hu.trans hv.symm
  · rintro rfl
    simpa using hs

#print axioms ReadOnceProduct.group_sum
#print axioms ReadOnceProduct.least_degree

/- A cell of the length matrix in rate.md carries the set p i j.
The row and column tests compare unordered support. -/
def LocalTests (a : I → X → Prop) (b : J → X → Prop) (p : I → J → X → Prop) : Prop :=
  (∀ i x, (∃ j, p i j x) ↔ a i x) ∧ (∀ j x, (∃ i, p i j x) ↔ b j x)

theorem unique_lists (a : I → X → Prop) (b : J → X → Prop)
    (disj : ∀ x j j', b j x → b j' x → j = j')
    (same : ∀ x, (∃ i, a i x) ↔ ∃ j, b j x) :
    ∃! p, LocalTests a b p := by
  refine ⟨fun i j x => a i x ∧ b j x, ⟨?_, ?_⟩, ?_⟩
  · intro i x
    constructor
    · rintro ⟨_, h, _⟩
      exact h
    · intro h
      obtain ⟨j, hj⟩ := (same x).mp ⟨i, h⟩
      exact ⟨j, h, hj⟩
  · intro j x
    constructor
    · rintro ⟨_, _, h⟩
      exact h
    · intro h
      obtain ⟨i, hi⟩ := (same x).mpr ⟨j, h⟩
      exact ⟨i, hi, h⟩
  · intro p hp
    funext i j x
    apply propext
    constructor
    · intro h
      exact ⟨(hp.1 i x).mp ⟨j, h⟩, (hp.2 j x).mp ⟨i, h⟩⟩
    · rintro ⟨hi, hj⟩
      obtain ⟨j', hj'⟩ := (hp.1 i x).mpr hi
      have eq := disj x j' j ((hp.2 j' x).mp ⟨i, hj'⟩) hj
      exact eq ▸ hj'

#print axioms ReadOnceProduct.unique_lists
end ReadOnceProduct
