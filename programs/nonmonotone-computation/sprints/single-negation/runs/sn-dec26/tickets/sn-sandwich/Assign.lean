import Mathlib.Data.Fintype.BigOperators

/-!
One selected negative per marker. The family of competitors is fixed before
the selection and can include all circuits up to a size bound.
-/
namespace Sandwich

open Fintype

theorem hitEach {C Z N : Type} [Fintype C] [Fintype Z] [Fintype N]
    (err : C → Z → N)
    (small : card C * (card N - 1) ^ card Z < card N ^ card Z) :
    ∃ table : Z → N, ∀ c, ∃ z, table z = err c z := by
  classical
  let avoid (c : C) := ∀ z : Z, {n : N // ¬n = err c z}
  let forget : (Σ c, avoid c) → Z → N := fun p z => (p.2 z).val
  have cnt (c : C) : card (avoid c) = (card N - 1) ^ card Z := by
    unfold avoid
    simp only [Fintype.card_pi, Fintype.card_subtype_compl, Fintype.card_subtype_eq,
      Finset.prod_const, Finset.card_univ]
  have less : card (Σ c, avoid c) < card (Z → N) := by
    rw [Fintype.card_sigma, Fintype.card_fun]
    simp only [cnt, Finset.sum_const, Finset.card_univ]
    exact small
  apply Classical.byContradiction
  intro h
  have surj : Function.Surjective forget := by
    intro t
    have missed : ∃ c, ∀ z, ¬t z = err c z := by
      apply Classical.byContradiction
      intro none
      apply h
      refine ⟨t, fun c => ?_⟩
      apply Classical.byContradiction
      intro bad
      exact none ⟨c, fun z hz => bad ⟨z,hz⟩⟩
    obtain ⟨c, hc⟩ := missed
    exact ⟨⟨c, fun z => ⟨t z, hc z⟩⟩, rfl⟩
  exact (not_le_of_gt less) (Fintype.card_le_of_surjective forget surj)

/-- If every marker restriction of every candidate accepts all the required
inputs, and no restriction computes the target, one negative table defeats all. -/
theorem forceError {C Z X : Type} [Fintype C] [Fintype Z] [Fintype X]
    (target : X → Prop) [DecidablePred target] (eval : C → Z → X → Prop)
    (contains : ∀ c z x, target x → eval c z x)
    (hard : ∀ c z, ¬∀ x, eval c z x ↔ target x)
    (small : card C * (card {x // ¬target x} - 1) ^ card Z <
      card {x // ¬target x} ^ card Z) :
    ∃ table : Z → {x // ¬target x}, ∀ c, ∃ z, eval c z (table z).val := by
  classical
  have failure (c : C) (z : Z) : ∃ x : {x // ¬target x}, eval c z x.val := by
    apply Classical.byContradiction
    intro no
    apply hard c z
    intro x
    refine ⟨fun hx => ?_, contains c z x⟩
    exact Classical.byContradiction fun hn => no ⟨⟨x,hn⟩,hx⟩
  obtain ⟨table, hits⟩ := hitEach (fun c z => (failure c z).choose) small
  refine ⟨table, fun c => ?_⟩
  obtain ⟨z, hz⟩ := hits c
  exact ⟨z, hz.symm ▸ (failure c z).choose_spec⟩

#print axioms hitEach
#print axioms forceError

end Sandwich
