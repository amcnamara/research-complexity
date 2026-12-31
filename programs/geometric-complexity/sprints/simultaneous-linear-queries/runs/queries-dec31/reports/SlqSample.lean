import SlqCapture

/- Count the pairs (request, sample) in two orders. No distributional
   assumption on matrices or queries is needed. -/
namespace SlqSample
open SlqQuery SlqCapture Finset
noncomputable section
open scoped Classical

variable {u : ℕ}

/-- Require the sample to contain a specified part of the list. If
    the list is short, use spare labels to make a requirement of size b. -/
theorem designate {I : Type} [Fintype I] [DecidableEq I] (S : Finset I) {b m : ℕ}
    (room : b ≤ Fintype.card I) (budget : S.card ≤ b + m) :
    ∃ B : Finset I, B.card = b ∧ ∀ X : Finset I, B ⊆ X → (S \ X).card ≤ m := by
  obtain ⟨C,_,cs,cc⟩ := exists_subsuperset_card_eq (empty_subset S)
    (show (∅ : Finset I).card ≤ min b S.card by simp) (min_le_right _ _)
  obtain ⟨B,cb,_,bc⟩ := exists_subsuperset_card_eq (subset_univ C)
    (show C.card ≤ b by omega) (by simpa using room)
  refine ⟨B,bc,fun X bx => ?_⟩
  have le := card_le_card (show C ⊆ S ∩ X from subset_inter cs (cb.trans bx))
  have := card_sdiff_add_card_inter S X
  omega

theorem many {I : Type} [Fintype I] [DecidableEq I] (S : Finset I) {b w m : ℕ}
    (bw : b ≤ w) (room : w ≤ Fintype.card I) (budget : S.card ≤ b + m) :
    (Fintype.card I - b).choose (w-b) ≤
      ((univ.powersetCard w).filter (fun X => (S \ X).card ≤ m)).card := by
  obtain ⟨B,bc,need⟩ := designate S (bw.trans room) budget
  let Y := (univ \ B).powersetCard (w-b)
  have cy : Y.card = (Fintype.card I - b).choose (w-b) := by
    unfold Y
    have h := card_sdiff_add_card_inter univ B
    rw [univ_inter,bc,card_univ] at h
    rw [card_powersetCard,show (univ \ B).card = Fintype.card I - b by omega]
  rw [← cy]
  have sub (X) (hx : X ∈ Y) : X ⊆ univ \ B := (mem_powersetCard.mp hx).1
  have dis (X) (hx : X ∈ Y) : Disjoint B X := by
    exact disjoint_left.mpr fun _ hi hix => (mem_sdiff.mp (sub X hx hix)).2 hi
  have undo (X) (hx : X ∈ Y) : (B ∪ X) \ B = X := by
    ext i
    have h (hi : i ∈ X) : i ∉ B := (mem_sdiff.mp (sub X hx hi)).2
    simp only [mem_sdiff, mem_union]
    tauto
  apply card_le_card_of_injOn (fun X => B ∪ X)
  · intro X hx
    apply mem_filter.mpr
    refine ⟨mem_powersetCard.mpr ⟨subset_univ _,?_⟩,need _ subset_union_left⟩
    rw [card_union_of_disjoint (dis _ hx),bc,(mem_powersetCard.mp hx).2]
    omega
  · intro X hx Z hz eq
    exact (undo X hx).symm.trans ((congrArg (fun R => R \ B) eq).trans (undo Z hz))

theorem doubleCount {I J : Type} (A : Finset I) (B : Finset J)
    (P : I → J → Prop) [∀ a b, Decidable (P a b)] {c d : ℕ}
    (low : ∀ a ∈ A, c ≤ (B.filter (P a)).card)
    (high : ∀ b ∈ B, (A.filter (fun a => P a b)).card ≤ d) :
    A.card * c ≤ B.card * d := by
  have l := sum_le_sum low
  have h := sum_le_sum high
  simp only [sum_const, smul_eq_mul, card_filter] at l h
  rw [sum_comm] at l
  exact l.trans h

/-- Every successful dictionary at worst-case budget b + u - j
    meets this inequality. This includes the empty list at query zero. -/
theorem count (hu : 0 < u) (D : Store u) (S : Policy u) (ok : spans D S)
    {j w b : ℕ} (hj : 0 < j) (ju : j ≤ u) (bw : b ≤ w) (room : w ≤ u^3)
    (budget : ∀ a, (S a).card ≤ b + (u-j)) :
    (u^4)^u * (u^3 - b).choose (w-b) ≤ (u^3).choose w * (u^4)^(w/j) := by
  let A := (univ : Finset (Request u))
  let B := (univ : Finset (Index u)).powersetCard w
  let P (a : Request u) (X : Finset (Index u)) := (S a \ X).card ≤ u-j
  have ac : A.card = (u^4)^u := by simp [A,Request,Fintype.card_fun]
  have bc : B.card = (u^3).choose w := by simp [B, Index,card_powersetCard]
  rw [← ac, ← bc]
  apply doubleCount A B P
  · intro a _
    have hr : w ≤ Fintype.card (Index u) := by simpa [Index] using room
    have h := many (S a) bw hr (budget a)
    rw [show Fintype.card (Index u) = u^3 by simp [Index]] at h
    exact h
  · intro X hx
    have h := captured hu D S ok X hj ju (A.filter (fun a => P a X))
      (fun _ ha => (mem_filter.mp ha).2)
    rwa [(mem_powersetCard.mp hx).2] at h

#print axioms many
#print axioms count

/-- Compare consecutive binomial coefficients, avoiding divisions. -/
theorem ratio {L w b h : ℕ} (cond : L ≤ h * (w-b)) :
    L.choose b ≤ h^b * w.choose b := by
  induction b with
  | zero => simp
  | succ b ih =>
    have old : L ≤ h * (w-b) := cond.trans (Nat.mul_le_mul_left _ (by omega))
    apply Nat.le_of_mul_le_mul_right _ (Nat.succ_pos b)
    rw [Nat.choose_succ_right_eq, mul_assoc, Nat.choose_succ_right_eq, pow_succ]
    calc
      _ ≤ (h^b * w.choose b) * (h * (w-b)) :=
        Nat.mul_le_mul (ih old) ((Nat.sub_le _ _).trans old)
      _ = _ := by ring

theorem finiteBound (hu : 0 < u) {j w b h : ℕ}
    (hj : 0 < j) (ju : j ≤ u) (bw : b ≤ w) (room : w ≤ u^3)
    (budget : T u ≤ b + (u-j)) (cond : u^3 ≤ h * (w-b)) :
    (u^4)^u ≤ (u^4)^(w/j) * h^b := by
  obtain ⟨D,S,hs,ok⟩ := (attained u).1
  have main := count hu D S ok hj ju bw room (fun a => (hs a).trans budget)
  have pos : 0 < (u^3-b).choose (w-b) * w.choose b :=
    Nat.mul_pos (Nat.choose_pos (by omega)) (Nat.choose_pos bw)
  apply Nat.le_of_mul_le_mul_right _ pos
  calc
    _ = ((u^4)^u * (u^3-b).choose (w-b)) * w.choose b := by ring
    _ ≤ ((u^3).choose w * (u^4)^(w/j)) * w.choose b := Nat.mul_le_mul_right _ main
    _ = (u^4)^(w/j) * ((u^3).choose w * w.choose b) := by ring
    _ = (u^4)^(w/j) * ((u^3).choose b * (u^3-b).choose (w-b)) := by rw [Nat.choose_mul room bw]
    _ ≤ (u^4)^(w/j) * ((h^b * w.choose b) * (u^3-b).choose (w-b)) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (ratio cond))
    _ = _ := by ring

#print axioms finiteBound
end
end SlqSample
