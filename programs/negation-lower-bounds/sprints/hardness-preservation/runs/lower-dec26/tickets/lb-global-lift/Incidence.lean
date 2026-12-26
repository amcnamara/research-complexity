import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace OrbitIncidence

/-- Quadruple of possibilities at an ordered site. The baseline is
    independent of the supplied template off the exact queries. -/
theorem guess {T Q : Type} (target : Q → T → Prop)
    (reply : T → Q → Prop) (base : Q → Prop)
    (order : Q → Q → Prop)
    (mono : ∀ s u v, order u v → reply s u → reply s v)
    (outside : ∀ s u, ¬target u s → (reply s u ↔ base u))
    (shared : ∀ s t u v, order u v → target u s → target v t →
        u = v)
    {s t : T} {u v : Q} (ord : order u v)
    (yes : reply s u) (no : ¬reply t v) :
    target u t ∨ target v s := by
  by_cases hu : target u t
  · exact Or.inl hu
  by_cases hv : target v s
  · exact Or.inr hv
  have b : base v := (outside s v hv).mp (mono s u v ord yes)
  have c : ¬base u := fun h => no (mono t u v ord ((outside t u hu).mpr h))
  exact False.elim (c ((outside s u (fun h => by
    have both : target v t := by
      by_contra hn
      exact no ((outside t v hn).mpr b)
    rw [← shared s t u v ord h both] at hv
    exact hv h)).mp yes))

open Finset

/-- An ordered comparison succeeds only if one endpoint guesses its
    partner. Each endpoint can list at most q partners, even adaptively. -/
theorem directed_count {V : Type} [Fintype V] [DecidableEq V]
    (e : Finset (V × V)) (l r : V → Finset V) (q : ℕ)
    (hl : ∀ v, (l v).card ≤ q) (hr : ∀ v, (r v).card ≤ q)
    (hit : ∀ p ∈ e, p.2 ∈ l p.1 ∨ p.1 ∈ r p.2) :
    e.card ≤ 2 * (Fintype.card V * q) := by
  let L := univ.biUnion fun v : V => (l v).image (fun w => (v,w))
  let R := univ.biUnion fun v : V => (r v).image (fun w => (w,v))
  have sub : e ⊆ L ∪ R := by
    rintro ⟨a,b⟩ h
    rcases hit (a,b) h with h' | h'
    · exact mem_union_left _ (mem_biUnion.mpr ⟨a,mem_univ _,mem_image.mpr ⟨b,h',rfl⟩⟩)
    · exact mem_union_right _ (mem_biUnion.mpr ⟨b,mem_univ _,mem_image.mpr ⟨a,h',rfl⟩⟩)
  have left : L.card ≤ Fintype.card V * q := by
    refine card_biUnion_le.trans ?_
    calc
      _ ≤ ∑ _v : V, q := sum_le_sum fun v _ => card_image_le.trans (hl v)
      _ = _ := by simp
  have right : R.card ≤ Fintype.card V * q := by
    refine card_biUnion_le.trans ?_
    calc
      _ ≤ ∑ _v : V, q := sum_le_sum fun v _ => card_image_le.trans (hr v)
      _ = _ := by simp
  rw [Nat.two_mul]
  exact (card_le_card sub).trans ((card_union_le _ _).trans (Nat.add_le_add left right))

#print axioms guess
#print axioms directed_count
end OrbitIncidence
