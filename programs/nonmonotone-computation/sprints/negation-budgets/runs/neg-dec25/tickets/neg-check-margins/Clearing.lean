import Mathlib.Data.Fintype.Card

/- Semantics of a table indexed by *sets*, independent of the order
   in which the corresponding erasures were requested. X records ones. -/
namespace MarginCheck
open Finset
variable {I : Type} [Fintype I] [DecidableEq I]

def clip (f : Finset I → Prop) (l w : ℕ) (X : Finset I) : Prop :=
  l + w ≤ X.card ∨ (l ≤ X.card ∧ f X)

noncomputable def bank (C : Finset I → Prop) (S : Finset I) : Finset I := by
  classical
  exact univ.filter fun i => i ∈ S ∨ C (insert i S)

theorem bank_mem (C : Finset I → Prop) (S : Finset I) (i : I) :
    i ∈ bank C S ↔ i ∈ S ∨ C (insert i S) := by
  classical
  simp [bank]

/-- C is the shared table for fixed input X, lower endpoint l and width w.
    P is a signed evaluation, positive in its second bank. -/
theorem shared (f : Finset I → Prop) (P : Finset I → Finset I → Prop)
    (inc : ∀ U V, U ⊆ V → f U → f V)
    (pos : ∀ U V W, V ⊆ W → P U V → P U W)
    (signs : ∀ U, P U (univ \ U) ↔ f U)
    (l w : ℕ) (X : Finset I) (C : Finset I → Prop)
    (leaf : ∀ S, S.card = w → (C S ↔ l ≤ (X \ S).card))
    (node : ∀ S, S.card < w → (C S ↔ l + (w - S.card) ≤ (X \ S).card ∨
      (l ≤ (X \ S).card ∧ P (X \ S) (bank C S)))) :
    ∀ d S, S.card + d = w → (C S ↔ clip f l d (X \ S)) := by
  intro d
  induction d with
  | zero =>
    intro S h
    rw [leaf S (by omega)]
    simp [clip]
    exact fun h _ => h
  | succ d ih =>
    intro S h
    have child (i : I) (hi : i ∉ S) :
        C (insert i S) ↔ clip f l d ((X \ S).erase i) := by
      have er : X \ insert i S = (X \ S).erase i := by
        ext j
        simp [and_comm, and_left_comm, and_assoc]
      rw [ih (insert i S) (by rw [card_insert_of_not_mem hi]; omega), er]
    rw [node S (by omega), show w - S.card = d+1 by omega]
    unfold clip
    by_cases top : l + (d+1) ≤ (X \ S).card
    · simp [top]
    by_cases bot : l ≤ (X \ S).card
    swap
    · simp [bot, top]
    simp only [top, bot, false_or, true_and]
    constructor
    · intro hP
      apply Classical.byContradiction
      intro hf
      have sub : bank C S ⊆ univ \ (X \ S) := by
        intro i hi
        refine mem_sdiff.mpr ⟨mem_univ _, ?_⟩
        intro hx
        have free := (mem_sdiff.mp hx).2
        have yes := (child i free).mp (((bank_mem C S i).mp hi).resolve_left free)
        have wt := card_erase_add_one hx
        rcases yes with above | ⟨_, ok⟩
        · omega
        · exact hf (inc _ _ (erase_subset _ _) ok)
      exact hf ((signs _).mp (pos _ _ _ sub hP))
    · intro hf
      refine pos _ _ _ ?_ ((signs _).mpr hf)
      intro i hi
      apply (bank_mem C S i).mpr
      by_cases already : i ∈ S
      · exact Or.inl already
      · have missing := (mem_sdiff.mp hi).2
        refine Or.inr ((child i already).mpr ?_)
        rw [erase_eq_of_not_mem missing]
        exact Or.inr ⟨bot, hf⟩

#print axioms shared
end MarginCheck
