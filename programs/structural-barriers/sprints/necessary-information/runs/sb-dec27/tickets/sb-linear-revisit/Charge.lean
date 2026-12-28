import Program

/-! Projected suffixes. Time is the number of remaining selected cells,
independent of the entrance past. Weights are in units of 2^(-z). -/
namespace Revisit.Gap
open Finset
open scoped Classical
noncomputable section

def times (a e : ℕ) := Ico (a+1 - 2*2^e) (a+1 - 2^e)
def weight (q z a t : ℕ) :=
  ∑ e ∈ Ico q z, if t ∈ times a e then 2^(z-e) else 0

lemma bounds {a e t : ℕ} (h : t ∈ times a e) : 2^e ≤ a-t ∧ a-t < 2*2^e ∧ t < a := by
  have := mem_Ico.mp h
  have := Nat.two_pow_pos e
  omega

lemma weight_eq {a e t q z : ℕ} (h : t ∈ times a e) (he : e ∈ Ico q z) :
    weight q z a t = 2^(z-e) := by
  unfold weight
  rw [sum_eq_single_of_mem e he, if_pos h]
  intro j _ hj
  apply if_neg
  intro ht
  have := bounds h
  have := bounds ht
  rcases lt_or_gt_of_ne hj with lt|gt
  · have := Slack.grow lt
    omega
  have := Slack.grow gt
  omega

lemma earned (q z a T : ℕ) (big : 2^z ≤ a) (last : a ≤ T) :
    ∑ t ∈ range T, weight q z a t = (z-q)*2^z := by
  unfold weight
  rw [sum_comm]
  have h (e : ℕ) (he : e ∈ Ico q z) :
      (∑ t ∈ range T, if t ∈ times a e then 2^(z-e) else 0) = 2^z := by
    have lt := (mem_Ico.mp he).2
    have := Slack.grow lt
    have sub : times a e ⊆ range T := fun _ ht => mem_range.mpr ((bounds ht).2.2.trans_le last)
    rw [← sum_filter,filter_mem_eq_inter,inter_eq_right.mpr sub,
      sum_const,nsmul_eq_mul,Nat.cast_id,times,Nat.card_Ico,
      show a + 1 - 2^e - (a+1-2*2^e) = 2^e by omega,
      Nat.mul_comm,Nat.pow_sub_mul_pow 2 lt.le]
  rw [sum_congr rfl h,sum_const,nsmul_eq_mul,Nat.cast_id,Nat.card_Ico]

variable {I V : Type} [DecidableEq I] [Fintype V]

def alive (S : V → Finset I) (C : Finset (Finset I)) (z t : ℕ) :=
  univ.filter (fun u : V ⊕ ↥C => Sum.elim (fun v => (S v).card = t)
    (fun D : ↥C => t ∈ Ico (D.val.card - 2^z) D.val.card) u)

omit [DecidableEq I] in
lemma life (S : V → Finset I) (C : Finset (Finset I)) (z T : ℕ) :
    ∑ t ∈ range T, (alive S C z t).card ≤ Fintype.card V + C.card * 2^z := by
  simp only [alive,card_filter]
  rw [sum_comm,Fintype.sum_sum_type]
  apply Nat.add_le_add
  · rw [← card_univ,card_eq_sum_ones]
    apply sum_le_sum
    intro v _
    rw [← card_filter]
    apply card_le_one.mpr
    intro a ha b hb
    have xa : (S v).card = a := (mem_filter.mp ha).2
    have xb : (S v).card = b := (mem_filter.mp hb).2
    exact xa.symm.trans xb
  rw [← Fintype.card_coe C,← card_univ,← Nat.cast_id (univ : Finset ↥C).card,
    ← nsmul_eq_mul,← sum_const]
  apply sum_le_sum
  intro D _
  rw [← card_filter]
  refine (card_le_card (t := Ico (D.val.card - 2^z) D.val.card) ?_).trans ?_
  · intro a ha
    exact (mem_filter.mp ha).2
  rw [Nat.card_Ico]
  generalize D.val.card = w
  generalize 2^z = k
  omega

def offer (S : V → Finset I) (q z : ℕ) (i : I) (D : Finset I) : Prop :=
  i ∈ D ∧ 2^z ≤ D.card ∧ ∀ l, 2^q ≤ l → l < 2^z →
    ∃ v, S v ⊆ D ∧ (S v).card + l = D.card ∧ i ∉ S v

theorem charge [Fintype I] (q z : ℕ) (G : Finset I) (C : Finset (Finset I)) (S : V → Finset I)
    (has : ∀ i ∈ G, ∃ D ∈ C, offer S q z i D) :
    (z-q)*G.card ≤ 2*(Fintype.card V + C.card * 2^z) := by
  have allD (i : I) : ∃ D, i ∈ G → D ∈ C ∧ offer S q z i D := by
    by_cases hi : i ∈ G
    · obtain ⟨D,hD⟩ := has i hi
      exact ⟨D,fun _ => hD⟩
    exact ⟨∅,fun h => False.elim (hi h)⟩
  choose D good using allD
  let label : V ⊕ ↥C → Finset I := Sum.elim S Subtype.val
  have price (t : ℕ) (_ : t ∈ range (Fintype.card I)) :
      (∑ i ∈ G, weight q z (D i).card t) ≤ (alive S C z t).card * (2*2^z) := by
    let w (i : I) := weight q z (D i).card t
    let J := G.filter fun i => 0 < w i
    have eq : (∑ i ∈ G, w i) = ∑ i ∈ J, w i := by
      unfold J
      rw [sum_filter]
      exact sum_congr rfl fun i _ => by split <;> omega
    refine eq.trans_le (Slack.contract J _ label w _ ?_)
    intro i hi
    obtain ⟨hi,hp⟩ := mem_filter.mp hi
    obtain ⟨hc,hin,_,tail⟩ := good i hi
    have ex : ∃ e ∈ Ico q z, t ∈ times (D i).card e := by
      by_contra! bad
      have hz : w i = 0 := sum_eq_zero fun e he => if_neg (bad e he)
      omega
    obtain ⟨e,he,ht⟩ := ex
    have ⟨lo,up⟩ := mem_Ico.mp he
    obtain ⟨ll,lh,lt⟩ := bounds ht
    have low := Nat.pow_le_pow_right (by decide : 0 < 2) lo
    have high := Slack.grow up
    obtain ⟨v,sub,sz,no⟩ := tail ((D i).card-t) (by omega) (by omega)
    have hv : Sum.inl v ∈ alive S C z t := by
      rw [alive,mem_filter]
      exact ⟨mem_univ _,show (S v).card = t by omega⟩
    have hd : Sum.inr (⟨D i,hc⟩ : ↥C) ∈ alive S C z t := by
      rw [alive,mem_filter]
      exact ⟨mem_univ _,show t ∈ Ico ((D i).card-2^z) (D i).card by
          rw [mem_Ico]; omega⟩
    refine ⟨_,hv,_,hd,no,hin,D i \ S v,?_,?_⟩
    · have := card_sdiff_add_card_eq_card sub
      have eqw : w i = 2^(z-e) := weight_eq ht he
      rw [eqw]
      apply (Nat.mul_le_mul_right _ (show (D i \ S v).card ≤ 2*2^e by omega)).trans
      rw [Nat.mul_assoc,Nat.mul_comm (2^e),Nat.pow_sub_mul_pow 2 up.le]
    intro j _ hj
    exact ⟨fun h => sub h,fun h => Classical.byContradiction fun hh => hj (mem_sdiff.mpr ⟨h,hh⟩)⟩
  have cost := sum_le_sum price
  rw [sum_comm,← Finset.sum_mul] at cost
  have pay (i : I) (hi : i ∈ G) := earned q z (D i).card (Fintype.card I)
    (good i hi).2.2.1 (card_le_univ _)
  rw [sum_congr rfl pay,sum_const,nsmul_eq_mul,Nat.cast_id] at cost
  have total := cost.trans (Nat.mul_le_mul_right _ (life S C z (Fintype.card I)))
  apply Nat.le_of_mul_le_mul_right _ (Nat.two_pow_pos z)
  convert total using 1 <;> ring

#print axioms charge
end
end Revisit.Gap
