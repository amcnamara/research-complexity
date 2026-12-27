import Direct

/-! Adapt the rank-use count in sb-missing-wires/ScaleUses.lean at
a66bf941472ee92715a34b725cf758d95d13d45d to two roles, with lag including
the extra one and a discount 2^j for group j. -/
namespace RareTransition
open Finset

def scales (E : Finset ℕ) (j lag : ℕ) :=
  E.filter (fun e => 2^e ≤ 2^(48+8*j)*lag ∧ lag ≤ 7*2^e)

theorem window (E : Finset ℕ) (j lag : ℕ) :
    (scales E j lag).card ≤ 52+8*j := by
  let S := scales E j lag
  by_cases h : S.Nonempty
  · let a := S.min' h
    have lo : lag ≤ 7*2^a := (mem_filter.mp (S.min'_mem h)).2.2
    have sub : S ⊆ Icc a (a+(51+8*j)) := by
      intro e he
      have hi := (mem_filter.mp he).2.1
      have bound : 2^e ≤ 2^(a+(51+8*j)) := by
        refine hi.trans ((Nat.mul_le_mul_left _ lo).trans ?_)
        rw [show a+(51+8*j) = (48+8*j)+(3+a) by omega,pow_add 2 (48+8*j) (3+a),pow_add 2 3]
        exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (by decide))
      exact mem_Icc.mpr ⟨S.min'_le e he,(Nat.pow_le_pow_iff_right (by decide)).mp bound⟩
    exact (card_le_card sub).trans (by rw [Nat.card_Icc]; omega)
  change S.card ≤ _
  simp [not_nonempty_iff_eq_empty.mp h]

variable {V : Type} [Fintype V] [DecidableEq V]

def role (E : Finset ℕ) (rank lag : V → ℕ) (c j τ : ℕ) :=
  univ.filter fun v => τ ∈ (scales E j (lag v)).image fun e => rank v + c*2^e

omit [DecidableEq V] in
theorem role_total (times E : Finset ℕ) (rank lag : V → ℕ) (c j : ℕ) :
    ∑ τ ∈ times, (role E rank lag c j τ).card ≤ Fintype.card V * (52+8*j) := by
  simp only [role,card_filter]
  rw [sum_comm]
  refine (sum_le_card_nsmul _ _ (52+8*j) ?_).trans_eq (by simp)
  intro v _
  rw [← card_filter]
  let labels := (scales E j (lag v)).image fun e => rank v + c*2^e
  have sub : (times.filter fun τ => τ ∈ labels) ⊆ labels := fun _ h => (mem_filter.mp h).2
  exact (card_le_card sub).trans (card_image_le.trans (window E j _))

/-- Sum the series without division by retaining the unused tail. -/
theorem discounted (N J : ℕ) (f : ℕ → ℕ)
    (term : ∀ j < J, f j * 2^j ≤ 3*N*(52+8*j)) :
    ∑ j ∈ range J, f j ≤ 360*N := by
  suffices (∑ j ∈ range J, f j)*2^J + (360+48*J)*N ≤ 360*N*2^J by
    exact Nat.le_of_mul_le_mul_right ((Nat.le_add_right _ _).trans this) (by positivity)
  induction J with
  | zero => simp
  | succ j ih =>
    have last := term j (by omega)
    have prev := ih (fun a ha => term a (by omega))
    rw [sum_range_succ,pow_succ]
    linarith

def ends (J : ℕ) (rank : V → ℕ) (root stop : V) (chosen : ℕ → ℕ → Finset V) (τ : ℕ) :=
  insert root (insert stop ((univ.filter fun v => rank v = τ) ∪
    (range J).biUnion fun j => chosen j τ))

theorem budget (J T : ℕ) (E : Finset ℕ) (rank lag : V → ℕ) (root stop : V)
    (chosen : ℕ → ℕ → Finset V)
    (len : T+1 ≤ 4*Fintype.card V)
    (cost : ∀ j < J, ∀ τ ≤ T, (chosen j τ).card * 2^j ≤
      (role E rank lag 6 j τ).card + 2*(role E rank lag 5 j τ).card) :
    ∑ τ ∈ range (T+1), (ends J rank root stop chosen τ).card ≤ 369*Fintype.card V := by
  let times := range (T+1)
  let total := fun j => ∑ τ ∈ times, (chosen j τ).card
  have disc : ∑ j ∈ range J, total j ≤ 360*Fintype.card V := by
    apply discounted
    intro j hj
    unfold total
    rw [sum_mul]
    refine (sum_le_sum (s := times) fun τ ht => cost j hj τ (by
      have := mem_range.mp ht; omega)).trans ?_
    rw [sum_add_distrib,← mul_sum]
    have a := role_total times E rank lag 6 j
    have b := role_total times E rank lag 5 j
    linarith
  have rhs : ∑ τ ∈ times, (univ.filter fun v => rank v = τ).card ≤ Fintype.card V := by
    rw [sum_card_fiberwise_eq_card_filter]
    exact (card_filter_le _ _).trans_eq card_univ
  have row (τ : ℕ) : (ends J rank root stop chosen τ).card ≤
      (univ.filter fun v => rank v = τ).card + (∑ j ∈ range J, (chosen j τ).card) + 1 + 1 := by
    unfold ends
    apply (card_insert_le _ _).trans
    apply Nat.add_le_add_right
    apply (card_insert_le _ _).trans
    apply Nat.add_le_add_right
    exact (card_union_le _ _).trans (Nat.add_le_add_left card_biUnion_le _)
  refine (sum_le_sum (s := times) fun τ _ => row τ).trans ?_
  simp only [sum_add_distrib,sum_const,nsmul_eq_mul,Nat.cast_id,mul_one]
  rw [sum_comm (s := times) (t := range J),show times.card = T+1 from card_range _]
  unfold total at disc
  omega

#print axioms budget
end RareTransition
