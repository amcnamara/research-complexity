import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Finset.Max

namespace Inactive

/-- A maximal rejecting mask in a finite partially ordered set.
This finite proof uses cardinality of the ambient Boolean mask as rank. -/
theorem maxReject {E : Type} [Fintype E] [DecidableEq E]
    (f : Finset E → Prop) (x : Finset E) (hx : ¬ f x) :
    ∃ y : Finset E, x ⊆ y ∧ ¬ f y ∧ ∀ e ∉ y, f (insert e y) := by
  classical
  let S := Finset.univ.filter fun y : Finset E => x ⊆ y ∧ ¬ f y
  have hs : S.Nonempty :=
    ⟨x, Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun _ h => h, hx⟩⟩
  obtain ⟨y, hy, hmax⟩ := S.exists_max_image Finset.card hs
  obtain ⟨hxy, bad⟩ := (Finset.mem_filter.mp hy).2
  refine ⟨y, hxy, bad, ?_⟩
  intro e miss
  by_contra no
  have mem : insert e y ∈ S :=
    Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun _ h => Finset.mem_insert_of_mem (hxy h), no⟩
  have le := hmax _ mem
  rw [Finset.card_insert_of_notMem miss] at le
  exact Nat.not_succ_le_self _ le

/-- Dropping the unique new edge from a perfect matching leaves the
partial permutation needed for one bridge. -/
theorem oneGap {V : Type} (edge : V → V → Prop)
    (bad : ¬ ∃ f : V → V, Function.Bijective f ∧ ∀ i, edge i (f i))
    (a b : V) (σ : V → V) (bij : Function.Bijective σ)
    (allowed : ∀ i, edge i (σ i) ∨ i = a ∧ σ i = b) :
    σ a = b ∧ ∀ i, i ≠ a → edge i (σ i) := by
  have rest (i) (ne : i ≠ a) : edge i (σ i) :=
    (allowed i).resolve_right (fun h => ne h.1)
  refine ⟨?_, rest⟩
  rcases allowed a with h | h
  · exfalso
    apply bad
    refine ⟨σ, bij, ?_⟩
    intro i
    by_cases e : i = a
    · exact e.symm ▸ h
    · exact rest i e
  · exact h.2

/-- A fixed embedding of tuples. Positive tests are below the embedded
word and replacing one dummy by a maximal negative gives an upper test. -/
theorem exchange {I E X : Type} [Fintype E] [DecidableEq E] [Preorder X]
    (f : Finset E → Prop) (G : X → Prop) (inc : Monotone G)
    (embed : (I → Finset E) → X)
    (yes : ∀ y, (∀ i, f (y i)) → ∃ u, u ≤ embed y ∧ G u)
    (no : ∀ y i z, y i ⊆ z → ¬ f z → (∀ e ∉ z, f (insert e z)) →
      ∃ v, embed y ≤ v ∧ ¬ G v)
    (y : I → Finset E) :
    G (embed y) ↔ ∀ i, f (y i) := by
  constructor
  · intro ok i
    by_contra bad
    obtain ⟨z, above, neg, maxed⟩ := maxReject f (y i) bad
    obtain ⟨v, up, fail⟩ := no y i z above neg maxed
    exact fail (inc up ok)
  · intro all
    obtain ⟨u, le, hu⟩ := yes y all
    exact inc le hu

#print axioms maxReject
#print axioms oneGap
#print axioms exchange

end Inactive
