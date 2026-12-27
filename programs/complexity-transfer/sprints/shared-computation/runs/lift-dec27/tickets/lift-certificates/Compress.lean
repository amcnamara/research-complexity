import Second

/-! Down-compression of a family of arbitrary orientation sets.
No projection onto any fixed set of cells can increase in size. -/
namespace Posterior
open Finset

variable {U : Type} [DecidableEq U]

def traceOn (B : Finset (Finset U)) (S : Finset U) :=
  B.image fun W => W ∩ S

def move (B : Finset (Finset U)) (i : U) (W : Finset U) :=
  if W.erase i ∈ B then W else W.erase i

def down (B : Finset (Finset U)) (i : U) := B.image (move B i)

variable {B : Finset (Finset U)} {W : Finset U} {i : U}

lemma stay (h : W ∈ B) (e : W.erase i ∈ B) : W ∈ down B i :=
  mem_image.mpr ⟨W,h,if_pos e⟩

lemma lower (i : U) (h : W ∈ B) : W.erase i ∈ down B i := by
  by_cases e : W.erase i ∈ B
  · exact stay e (by simpa)
  · exact mem_image.mpr ⟨W,h,if_neg e⟩

lemma downCard (B : Finset (Finset U)) (i : U) : (down B i).card = B.card := by
  apply card_image_iff.mpr
  intro X hx Y hy eq
  change X ∈ B at hx
  change Y ∈ B at hy
  unfold move at eq
  split_ifs at eq with x y y
  · exact eq
  · exact False.elim (y (eq ▸ hx))
  · exact False.elim (x (eq.symm ▸ hy))
  · have ix : i ∈ X := by
      by_contra h
      exact x (by simpa [erase_eq_of_not_mem h] using hx)
    have iy : i ∈ Y := by
      by_contra h
      exact y (by simpa [erase_eq_of_not_mem h] using hy)
    simpa [insert_erase ix,insert_erase iy] using congrArg (insert i) eq

lemma downTrace (B : Finset (Finset U)) (i : U) (S : Finset U) :
    (traceOn (down B i) S).card ≤ (traceOn B S).card := by
  apply le_trans _ (downCard (traceOn B S) i).le
  apply card_le_card
  intro Z hz
  obtain ⟨X,hx,rfl⟩ := mem_image.mp hz
  obtain ⟨Y,hy,rfl⟩ := mem_image.mp hx
  have present {T} (t : T ∈ B) : T ∩ S ∈ traceOn B S :=
    mem_image_of_mem (fun W => W ∩ S) t
  unfold move
  split
  · rename_i e
    exact stay (present hy) (by rw [← erase_inter]; exact present e)
  · rw [erase_inter]
    exact lower _ (present hy)

def ClosedAt (B : Finset (Finset U)) (j : U) := ∀ W ∈ B, W.erase j ∈ B

lemma closedOwn (B : Finset (Finset U)) (i : U) : ClosedAt (down B i) i := by
  intro W hw
  obtain ⟨X,hx,rfl⟩ := mem_image.mp hw
  unfold move
  split
  · exact lower i hx
  · simpa using lower i hx

lemma closedOther {j : U} (i : U) (cl : ClosedAt B j) : ClosedAt (down B i) j := by
  intro W hw
  obtain ⟨X,hx,rfl⟩ := mem_image.mp hw
  unfold move
  split
  · rename_i e
    apply stay (cl X hx)
    rw [erase_right_comm]
    exact cl _ e
  · rw [erase_right_comm]
    exact lower i (cl X hx)

lemma compress [Fintype U] (B : Finset (Finset U)) :
    ∃ C, C.card = B.card ∧ (∀ S, (traceOn C S).card ≤ (traceOn B S).card) ∧
      (∀ W ∈ C, ∀ D, D ⊆ W → D ∈ C) := by
  have aux (T : Finset U) :
      ∃ C, C.card = B.card ∧ (∀ S, (traceOn C S).card ≤ (traceOn B S).card) ∧
        (∀ i ∈ T, ClosedAt C i) := by
    induction T using Finset.induction_on with
    | empty => exact ⟨B,rfl,fun _ => le_rfl,by simp⟩
    | @insert i T _ ih =>
      obtain ⟨C,c,le,cl⟩ := ih
      refine ⟨down C i,(downCard C i).trans c,fun S => (downTrace C i S).trans (le S),?_⟩
      intro j hj
      rcases mem_insert.mp hj with e|m
      · subst j
        exact closedOwn C i
      · exact closedOther i (cl _ m)
  obtain ⟨C,c,le,cl⟩ := aux univ
  refine ⟨C,c,le,?_⟩
  intro W hw D sub
  have diff (J : Finset U) : W \ J ∈ C := by
    induction J using Finset.induction_on with
    | empty => simpa
    | @insert j J _ ih =>
      rw [sdiff_insert]
      exact cl _ (mem_univ j) _ ih
  simpa [Finset.sdiff_sdiff_eq_self sub] using diff (W \ D)

def unused (B : Finset (Finset U)) (S : Finset U) := S.powerset \ traceOn B S

lemma unusedCard (B : Finset (Finset U)) (S : Finset U) :
    (unused B S).card = S.powerset.card - (traceOn B S).card := by
  apply card_sdiff
  intro T h
  obtain ⟨W,_,rfl⟩ := mem_image.mp h
  exact mem_powerset.mpr inter_subset_right

/-- For each projection, the available missing patterns inject into the
new missing patterns, preserving the number selected on that tuple. -/
lemma renameMissing {C : Finset (Finset U)}
    (le : ∀ S, (traceOn C S).card ≤ (traceOn B S).card) :
    ∃ f : Finset U → Finset U → Finset U, ∀ S,
      (∀ P ∈ unused B S, f S P ∈ unused C S) ∧ Set.InjOn (f S) ↑(unused B S) := by
  classical
  have emb (S) : Nonempty (↥(unused B S) ↪ ↥(unused C S)) := by
    apply Function.Embedding.nonempty_of_card_le
    rw [Fintype.card_coe,Fintype.card_coe,unusedCard,unusedCard]
    exact Nat.sub_le_sub_left (le S) _
  let e := fun S => Classical.choice (emb S)
  refine ⟨fun S P => if h : P ∈ unused B S then (e S ⟨P,h⟩).val else ∅,?_⟩
  intro S
  constructor
  · intro P h
    simp only [dif_pos h]
    exact (e S ⟨P,h⟩).property
  · intro P hp Q hq eq
    change P ∈ unused B S at hp
    change Q ∈ unused B S at hq
    simp only [dif_pos hp,dif_pos hq] at eq
    exact congrArg Subtype.val ((e S).injective (Subtype.ext eq))

#print axioms compress
#print axioms renameMissing
end Posterior
