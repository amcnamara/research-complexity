import Mathlib.Data.Finset.Card
import Mathlib.Logic.Function.Basic

namespace Sweep
open Finset

variable {V B : Type} [DecidableEq V]

/-- E records cross edges between physical signs.
    For any one pin, there is another sign with at most one outside neighbor.
    In the degree-zero case the proposed endpoint may be arbitrary. -/
def Sparse (E : V → B → V → B → Prop) : Prop :=
  ∀ v t, ∃ p, p ≠ t ∧ ∃ w q, ∀ u z, E v p u z → u = w ∧ z = q

/-- Higher ranks go first. Every edge out of a designated surviving sign
    into a later block hits its actual pin. One pin may be prescribed. -/
theorem order {E : V → B → V → B → Prop} (h : Sparse E)
    (s : Finset V) (root : V) (a : B) :
    ∃ (t : V → B) (r : V → ℕ),
      (root ∈ s → t root = a) ∧
      (∀ v ∈ s, r v < s.card) ∧
      (∀ v ∈ s, ∀ u ∈ s, r v = r u → v = u) ∧
      ∀ v ∈ s, ∃ p, p ≠ t v ∧
        ∀ u ∈ s, r u < r v → ∀ z, E v p u z → z = t u := by
  classical
  induction s using Finset.strongInductionOn generalizing root a with
  | _ s ih =>
    by_cases hs : s.Nonempty
    · obtain ⟨v, hv, hr⟩ : ∃ v ∈ s, (root ∈ s → v = root) := by
        by_cases hr : root ∈ s
        · exact ⟨root, hr, fun _ => rfl⟩
        · exact ⟨hs.choose, hs.choose_spec, fun f => (hr f).elim⟩
      obtain ⟨p, hp, w, q, he⟩ := h v a
      obtain ⟨t, r, ht, hb, hi, ho⟩ :=
        ih (s.erase v) (erase_ssubset hv) w q
      have hcard : (s.erase v).card < s.card := card_lt_card (erase_ssubset hv)
      let T := Function.update t v a
      let R := Function.update r v (s.erase v).card
      have hT : T v = a := Function.update_self _ _ _
      have hR : R v = (s.erase v).card := Function.update_self _ _ _
      have aux (u : V) (hu : u ∈ s) (ne : u ≠ v) :
          u ∈ s.erase v ∧ T u = t u ∧ R u = r u ∧ R u < R v := by
        have hm := mem_erase.mpr ⟨ne, hu⟩
        have huR : R u = r u := Function.update_of_ne ne _ _
        exact ⟨hm, Function.update_of_ne ne _ _, huR, by rw [huR, hR]; exact hb u hm⟩
      refine ⟨T, R, ?_, ?_, ?_, ?_⟩
      · intro hroot
        rw [← hr hroot, hT]
      · intro u hu
        by_cases huv : u = v
        · rw [huv, hR]; exact hcard
        · exact lt_trans (aux u hu huv).2.2.2 (hR ▸ hcard : R v < s.card)
      · intro u hu x hx eq
        by_cases huv : u = v
        · subst u
          by_contra ne
          exact (aux x hx (Ne.symm ne)).2.2.2.ne eq.symm
        by_cases hxv : x = v
        · subst x
          exact ((aux u hu huv).2.2.2.ne eq).elim
        obtain ⟨um, _, ur, _⟩ := aux u hu huv
        obtain ⟨xm, _, xr, _⟩ := aux x hx hxv
        exact hi u um x xm (ur.symm.trans (eq.trans xr))
      · intro u hu
        by_cases huv : u = v
        · subst u
          refine ⟨p, by rw [hT]; exact hp, ?_⟩
          intro x hx hxv z edge
          have ne : x ≠ v := fun e => hxv.ne (congrArg R e)
          obtain ⟨rfl, rfl⟩ := he x z edge
          obtain ⟨hm, ht', _, _⟩ := aux x hx ne
          exact ((ht'.trans (ht hm))).symm
        obtain ⟨um, ut, ur, ub⟩ := aux u hu huv
        obtain ⟨b, hne, hlate⟩ := ho u um
        refine ⟨b, by rw [ut]; exact hne, ?_⟩
        intro x hx hxu z edge
        have ne : x ≠ v := fun e => (lt_trans hxu ub).ne (congrArg R e)
        obtain ⟨xm, xt, xr, _⟩ := aux x hx ne
        rw [xt]
        exact hlate x xm (by rw [← xr, ← ur]; exact hxu) z edge
    · rw [not_nonempty_iff_eq_empty.mp hs]
      exact ⟨fun _ => a, fun _ => 0, by simp⟩

#print axioms order
end Sweep
