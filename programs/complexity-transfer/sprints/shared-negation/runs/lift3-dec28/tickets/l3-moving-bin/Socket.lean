import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image

namespace MovingBin

/-- A certificate of the old value at x must read the changed coordinate. -/
theorem mustRead {I : Type} (f : (I → Bool) → Bool)
    (x y : I → Bool) (e : I) (s : Finset I)
    (cert : ∀ z, (∀ i ∈ s, z i = x i) → f z = f x)
    (outside : ∀ i, i ≠ e → y i = x i)
    (diff : f y ≠ f x) : e ∈ s := by
  by_contra miss
  exact diff (cert y fun i hi => outside i fun h => miss (h ▸ hi))

/-- Distinct alternatives change disjoint subsets of the coordinates
other than e. The same statement applies to adding a triple at the
empty socket and to removing an edge of the complete auxiliary path. -/
theorem missedAlternative {I J : Type} [DecidableEq I]
    (f : (I → Bool) → Bool) (x y : I → Bool)
    (e : I) (s : Finset I) (a : Finset J) (u : J → I → Bool)
    (small : s.card ≤ a.card)
    (cert : ∀ z, (∀ i ∈ s, z i = x i) → f z = f x)
    (outside : ∀ i, i ≠ e → y i = x i)
    (diff : f y ≠ f x)
    (fixed : ∀ j ∈ a, u j e = x e)
    (apart : ∀ j ∈ a, ∀ k ∈ a, ∀ i, u j i ≠ x i → u k i ≠ x i → j = k) :
    ∃ j ∈ a, f (u j) = f x := by
  classical
  have he := mustRead f x y e s cert outside diff
  by_contra none
  have touch (j : J) (hj : j ∈ a) : ∃ i ∈ s, u j i ≠ x i := by
    by_contra h
    apply none
    refine ⟨j,hj,cert _ ?_⟩
    exact fun i hi => by_contra fun neq => h ⟨i,hi,neq⟩
  let w (j : J) := if h : j ∈ a then Classical.choose (touch j h) else e
  have hit (j : J) (hj : j ∈ a) : w j ∈ s ∧ u j (w j) ≠ x (w j) := by
    simp only [w, dif_pos hj]
    exact Classical.choose_spec (touch j hj)
  have count : a.card ≤ (s.erase e).card := by
    apply Finset.card_le_card_of_injOn w
    · intro j hj
      refine Finset.mem_erase.mpr ⟨?_,(hit j hj).1⟩
      intro eq
      have bad := (hit j hj).2
      rw [eq] at bad
      exact bad (fixed j hj)
    · intro j hj k hk eq
      have bad := (hit j hj).2
      rw [eq] at bad
      exact apart j hj k hk _ bad (hit k hk).2
  have strict := Finset.card_erase_lt_of_mem he
  omega

#print axioms mustRead
#print axioms missedAlternative
end MovingBin
