import Mathlib.Data.Nat.Choose.Bounds
import SlqSample

/- Stress the same counting argument. A full list may meet a sample
   through ANY of its sufficiently large subsets. Even that event is
   too infrequent in expectation at five times the side length. -/
namespace SlqLimit
open SlqQuery SlqCapture SlqSample Finset
noncomputable section
open scoped Classical

variable {I : Type} [Fintype I] [DecidableEq I]

def caught (S : Finset I) (w m : ℕ) : Finset (Finset I) :=
  (univ.powersetCard w).filter (fun X => (S \ X).card ≤ m)

theorem extendCount (B : Finset I) (w : ℕ) :
    ((univ.powersetCard w).filter (fun X => B ⊆ X)).card ≤
      (Fintype.card I - B.card).choose (w-B.card) := by
  let f (X : Finset I) := X \ B
  have h : (univ \ B).card = Fintype.card I - B.card := by
    have he := card_sdiff_add_card_inter univ B
    rw [univ_inter,card_univ] at he
    omega
  rw [← h, ← card_powersetCard]
  apply card_le_card_of_injOn f
  · intro X hx
    obtain ⟨hw,sub⟩ := mem_filter.mp hx
    have hc := card_sdiff_add_card_inter X B
    rw [inter_eq_right.mpr sub, (mem_powersetCard.mp hw).2] at hc
    refine mem_powersetCard.mpr ⟨fun i hi => mem_sdiff.mpr
      ⟨mem_univ _,(mem_sdiff.mp hi).2⟩, ?_⟩
    unfold f
    omega
  · intro X hx Y hy eq
    have sx := (mem_filter.mp hx).2
    have sy := (mem_filter.mp hy).2
    have rX : f X ∪ B = X := sdiff_union_of_subset sx
    have rY : f Y ∪ B = Y := sdiff_union_of_subset sy
    rw [← rX,eq,rY]

theorem unionCost (S : Finset I) (w b m : ℕ) (enough : b+m ≤ S.card) :
    (caught S w m).card ≤ S.card.choose b * (Fintype.card I-b).choose (w-b) := by
  let C (B : Finset I) := (univ.powersetCard w).filter (fun X => B ⊆ X)
  have sub : caught S w m ⊆ (S.powersetCard b).biUnion C := by
    intro X hx
    obtain ⟨wx,hm⟩ := mem_filter.mp hx
    have := card_sdiff_add_card_inter S X
    obtain ⟨B,_,hb,bc⟩ := exists_subsuperset_card_eq (empty_subset (S ∩ X))
      (show (∅ : Finset I).card ≤ b by simp) (by omega)
    refine mem_biUnion.mpr ⟨B, mem_powersetCard.mpr ⟨hb.trans inter_subset_left,bc⟩,?_⟩
    exact mem_filter.mpr ⟨wx, hb.trans inter_subset_right⟩
  refine (card_le_card sub).trans (card_biUnion_le.trans ?_)
  have h (B) (hb : B ∈ S.powersetCard b) :
      (C B).card ≤ (Fintype.card I-b).choose (w-b) := by
    have he := extendCount B w
    rw [(mem_powersetCard.mp hb).2] at he
    exact he
  simpa [card_powersetCard] using sum_le_sum h

theorem ratio {L w b h : ℕ} (hw : h*w ≤ L) (hp : 1 ≤ h) (bw : b ≤ w) :
    h^b * w.choose b ≤ L.choose b := by
  induction b with
  | zero => simp
  | succ b ih =>
    have le : h*(w-b) ≤ L-b := by
      rw [Nat.mul_sub]
      have hb : b ≤ h*b := Nat.le_mul_of_pos_left b hp
      omega
    apply Nat.le_of_mul_le_mul_right _ (Nat.succ_pos b)
    rw [mul_assoc,Nat.choose_succ_right_eq,Nat.choose_succ_right_eq,pow_succ]
    calc
      _ = (h^b*w.choose b)*(h*(w-b)) := by ring
      _ ≤ _ := Nat.mul_le_mul (ih (by omega)) le

theorem frequency (S : Finset I) (w b m h : ℕ) (enough : b+m ≤ S.card)
    (hw : h*w ≤ Fintype.card I) (hp : 1 ≤ h) :
    h^b * (caught S w m).card ≤ S.card.choose b * (Fintype.card I).choose w := by
  by_cases bw : b ≤ w
  · have room : w ≤ Fintype.card I := (Nat.le_mul_of_pos_left w hp).trans hw
    have pos := Nat.choose_pos bw
    apply Nat.le_of_mul_le_mul_right _ pos
    calc
      _ ≤ h^b * (S.card.choose b * (Fintype.card I-b).choose (w-b)) * w.choose b :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (unionCost S w b m enough))
      _ = S.card.choose b * ((h^b*w.choose b) * (Fintype.card I-b).choose (w-b)) := by ring
      _ ≤ S.card.choose b * ((Fintype.card I).choose b * (Fintype.card I-b).choose (w-b)) :=
        Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (ratio hw hp bw))
      _ = _ := by rw [← Nat.choose_mul room bw, mul_assoc]
  · have he : caught S w m = ∅ := by
      apply eq_empty_of_forall_not_mem
      intro X hx
      obtain ⟨wx,hm⟩ := mem_filter.mp hx
      have hX := (mem_powersetCard.mp wx).2
      have hc := card_sdiff_add_card_inter S X
      have ht := card_le_card (show S ∩ X ⊆ X from inter_subset_right)
      omega
    simp [he]

variable {u j w : ℕ}

/-- The full hit probability, allowing every possible captured subset,
    is below 1/K^u when a list has exactly 5u labels and w < uj. -/
theorem sparse (hu : 2^20 ≤ u) (ju : j ≤ u) (hw : w < u*j)
    (S : Finset (Index u)) (hs : S.card = 5*u) :
    (u^4)^u * (caught S w (u-j)).card < (u^3).choose w := by
  have hp : 0 < u := by omega
  have wu : w ≤ u^2 := hw.le.trans (by rw [pow_two]; exact Nat.mul_le_mul_left _ ju)
  have room : w ≤ u^3 := wu.trans (Nat.pow_le_pow_right hp (by decide))
  let b := 4*u+j
  have cost : b + (u-j) ≤ S.card := by unfold b; omega
  have hC := Nat.choose_le_two_pow S.card b (by omega)
  have C : S.card.choose b < 2^(5*u) := hs ▸ hC
  suffices ∃ h : ℕ, 1 ≤ h ∧ h*w ≤ u^3 ∧ (u^4)^u * 2^(5*u) ≤ h^b by
    obtain ⟨h,hp',cap,coeff⟩ := this
    have card : Fintype.card (Index u) = u^3 := by simp [Index]
    have fr := frequency S w b (u-j) h cost (by rwa [card]) hp'
    rw [card] at fr
    apply lt_of_mul_lt_mul_left _ (Nat.zero_le (2^(5*u)))
    calc
      _ = ((u^4)^u * 2^(5*u)) * (caught S w (u-j)).card := by ring
      _ ≤ h^b * (caught S w (u-j)).card := Nat.mul_le_mul_right _ coeff
      _ ≤ _ := fr
      _ < _ := Nat.mul_lt_mul_of_pos_right C (Nat.choose_pos room)
  by_cases small : 4*j ≤ u
  · refine ⟨4*u,by omega,?_,?_⟩
    · calc
        _ ≤ 4*u*(u*j) := Nat.mul_le_mul_left _ hw.le
        _ = u^2*(4*j) := by ring
        _ ≤ u^2*u := Nat.mul_le_mul_left _ small
        _ = _ := by ring
    · have hx : 2^(5*u) ≤ (4:ℕ)^(4*u) := by
        rw [show (4:ℕ) = 2^2 by decide,← pow_mul]
        exact Nat.pow_le_pow_right (by decide) (by omega)
      calc
        _ ≤ (u^4)^u * 4^(4*u) := Nat.mul_le_mul_left _ hx
        _ = (4*u)^(4*u) := by rw [mul_pow,← pow_mul,Nat.mul_comm (u^(4*u))]
        _ ≤ _ := Nat.pow_le_pow_right (by omega) (by unfold b; omega)
  · refine ⟨u,hp,?_,?_⟩
    · exact (Nat.mul_le_mul_left _ wu).trans_eq (by ring)
    · have hx : 2^(5*u) ≤ u^j := by
        calc
          _ ≤ 2^(20*j) := Nat.pow_le_pow_right (by decide) (by omega)
          _ = (2^20)^j := pow_mul _ _ _
          _ ≤ _ := Nat.pow_le_pow_left hu _
      exact (Nat.mul_le_mul_left _ hx).trans_eq (by rw [← pow_mul,← pow_add])

/-- With one prescribed 5u-set for each query, at every fixed sample
    size in the nontrivial regime some sample captures no list. No
    assertion is made that these lists recover anything. -/
theorem emptySample (hu : 2^20 ≤ u) (ju : j ≤ u) (hw : w < u*j)
    (S : Policy u) (hs : ∀ a, (S a).card = 5*u) :
    ∃ X : Finset (Index u), X.card = w ∧ ∀ a, u-j < (S a \ X).card := by
  let C := fun a => caught (S a) w (u-j)
  let A := (univ : Finset (Request u))
  let B := (univ : Finset (Index u)).powersetCard w
  have hp : 0 < u := by omega
  have ac : A.card = (u^4)^u := by simp [A,Request,Fintype.card_fun]
  have bc : B.card = (u^3).choose w := by simp [B, Index,card_powersetCard]
  have ap : 0 < A.card := by rw [ac]; exact Nat.pow_pos (Nat.pow_pos hp)
  have cmp : (A.biUnion C).card < B.card := by
    apply lt_of_le_of_lt card_biUnion_le
    apply lt_of_mul_lt_mul_left _ (Nat.zero_le A.card)
    rw [mul_sum]
    have bound := sum_lt_sum_of_nonempty (card_pos.mp ap)
      (fun a _ => (show A.card * (C a).card < B.card by
        rw [ac,bc]; exact sparse hu ju hw (S a) (hs a)))
    simpa using bound
  obtain ⟨X,hx,hc⟩ := exists_mem_not_mem_of_card_lt_card cmp
  refine ⟨X,(mem_powersetCard.mp hx).2,fun a => ?_⟩
  by_contra! h
  exact hc (mem_biUnion.mpr ⟨a,mem_univ _,mem_filter.mpr ⟨hx,h⟩⟩)

#print axioms unionCost
#print axioms frequency
#print axioms sparse
#print axioms emptySample
end
end SlqLimit
