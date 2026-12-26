import Puncture

/-! Independent two-bit translations inside one fiber. A full projected
set supplies a basis of images. No simultaneous independence assumption
on all valid tags is needed. -/
namespace Mobile
open Module Finset
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite

def bit (p : Prop) : ℝ := if p then 1 else 0

theorem bit_nonneg (p : Prop) : 0 ≤ bit p := by unfold bit; split <;> norm_num

theorem atMost (r : Pair → Prop) (h : ∃ v, ¬ r v) (u : Pair) :
    (∑ a, bit (r (u+a))) ≤ 3 := by
  have perm := Equiv.sum_comp (Equiv.addLeft u) (fun v => bit (r v))
  change (∑ a, bit (r (u+a))) = _ at perm
  obtain ⟨v,hv⟩ := h
  have card : Fintype.card Pair = 4 := by simp [Pair,K,ZMod.card,Fintype.card_prod]
  rw [perm,← add_sum_erase _ _ (mem_univ v),show bit (r v) = 0 by simp [bit,hv],zero_add]
  have bound := sum_le_card_nsmul (univ.erase v) (fun a => bit (r a)) 1
    (fun a _ => by by_cases h : r a <;> simp [bit,h])
  simpa [card_erase_of_mem (mem_univ v),card] using bound

theorem independent {X J : Type} [AddCommGroup X] [Fintype X]
    (cell : X → Prop) (val : X → J → Pair) (ok : J → Pair → Prop)
    (miss : ∀ i, ∃ c, ¬ ok i c) (G : Finset J)
    (shift : ∀ i ∈ G, ∀ c : Pair, ∃ y, ∀ x,
      (cell (x+y) ↔ cell x) ∧ val (x+y) i = val x i + c ∧
        ∀ l ∈ G, l ≠ i → val (x+y) l = val x l) :
    (∑ x, bit (cell x ∧ ∀ i ∈ G, ok i (val x i))) ≤
       (3/4)^G.card * ∑ x, bit (cell x) := by
  induction G using Finset.induction_on with
  | empty => simp
  | @insert i G hi ih =>
    let B (x : X) := bit (cell x ∧ ∀ l ∈ G, ok l (val x l))
    let F (x : X) := bit (cell x ∧ ∀ l ∈ insert i G, ok l (val x l))
    choose y fix using shift i (mem_insert_self ..)
    have step (x : X) : (∑ c, F (x+y c)) ≤ 3 * B x := by
      have eq (c : Pair) : F (x+y c) = bit (ok i (val x i+c)) * B x := by
        obtain ⟨stay,hit,other⟩ := fix c x
        have hold : (∀ l ∈ G, ok l (val (x+y c) l)) ↔ (∀ l ∈ G, ok l (val x l)) :=
          forall_congr' fun l => forall_congr' fun hl => by
            rw [other l (mem_insert_of_mem hl) (fun e => hi (e ▸ hl))]
        simp only [F,B,forall_mem_insert,stay,hit,hold,bit]
        by_cases e : ok i (val x i + c) <;> simp [e]
      simp_rw [eq]
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right (atMost _ (miss i) _) (bit_nonneg _)
    have total := sum_le_sum (s := univ) (fun x _ => step x)
    have perm (c : Pair) : (∑ x, F (x+y c)) = ∑ x, F x :=
      Equiv.sum_comp (Equiv.addRight (y c)) F
    have card : Fintype.card Pair = 4 := by simp [Pair,K,ZMod.card,Fintype.card_prod]
    rw [sum_comm,← mul_sum] at total
    simp only [perm,sum_const,card_univ,card,nsmul_eq_mul,Nat.cast_ofNat] at total
    have rest := ih (fun j hj c => by
      obtain ⟨z,hz⟩ := shift j (mem_insert_of_mem hj) c
      exact ⟨z,fun x => ⟨(hz x).1,(hz x).2.1,fun l hl => (hz x).2.2 l (mem_insert_of_mem hl)⟩⟩)
    rw [card_insert_of_not_mem hi,pow_succ]
    unfold F B at total
    linarith

variable {V : Type} [AddCommGroup V] [Module K V] {j : ℕ}

theorem select_basis (p : Maps V j) (Y : Set V) (full : Full j (p '' Y)) :
    ∃ z : Fin j → V, (∀ i, z i ∈ Y) ∧
      ∃ b : Basis (Fin j) K (Vec j), ∀ i, p (z i) = b i := by
  obtain ⟨Z,sub,hz,li⟩ := exists_linearIndependent K (p '' Y)
  have span : ⊤ ≤ Submodule.span K (Set.range ((↑) : Z → Vec j)) := by
    rw [Subtype.range_coe,hz,full.2.2]
  let b := Basis.mk li span
  have size : Fintype.card Z = j := by
    rw [← finrank_eq_card_basis b,Module.finrank_fintype_fun_eq_card,Fintype.card_fin]
  let e := Fintype.equivFinOfCardEq size
  have fromY (i : Fin j) : b.reindex e i ∈ p '' Y := by
    rw [Basis.reindex_apply,show b = _ from rfl,Basis.mk_apply]
    exact sub (e.symm i).2
  choose z mem hit using fromY
  exact ⟨z,mem,b.reindex e,hit⟩

#print axioms Mobile.independent
#print axioms Mobile.select_basis
end
end Mobile
