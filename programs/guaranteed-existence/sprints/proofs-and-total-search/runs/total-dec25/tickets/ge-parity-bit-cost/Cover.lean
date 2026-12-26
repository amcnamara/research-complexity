import Recenter

/-! A cover by any finite family of decoders on the same inputs.
The initial tag event is charged once per distinct tag. -/
namespace NameBits
open Module Finset Mobile
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {t r n : ℕ} {E : Type} [AddCommGroup E] [Module K E] [Finite E]
variable {P : Cuts t E} {ok : Rule t E} {W : Type} [Fintype W]

theorem cover (sep : Separate P) (miss : ∀ v i, ∃ c, ¬ ok v i c)
    (w : W → E) (H : W → Decoder P n r)
    (covers : ∀ x, ∃ v, good P ok x (answer (w v) (H v) x)) :
    1 ≤ ((univ.image w).card : ℝ) * (3/4)^t + Fintype.card W * cost t r n 0 := by
  let I := univ.image w
  let C (x : Problem t E) := ∃ v : I, good P ok x v.val
  let D (x : Problem t E) := ∃ v, answer (w v) (H v) x ≠ w v ∧
    good P ok x (answer (w v) (H v) x)
  have split : mass (fun _ : Problem t E => True) ≤ mass C + mass D := by
    apply mass_two
    intro x _
    obtain ⟨v,valid⟩ := covers x
    by_cases e : answer (w v) (H v) x = w v
    · rw [e] at valid
      exact Or.inl ⟨⟨w v,mem_image_of_mem w (mem_univ v)⟩,valid⟩
    exact Or.inr ⟨v,e,valid⟩
  let N : ℝ := Fintype.card (Problem t E)
  have left : mass C ≤ I.card * ((3/4)^t * N) := by
    have b := sum_le_card_nsmul (univ : Finset I) (fun v => mass (fun x => good P ok x v.val))
      ((3/4)^t*N) (fun v _ => initial P miss v.val)
    rw [card_univ,Fintype.card_coe,nsmul_eq_mul] at b
    exact (mass_union (fun v : I => fun x => good P ok x v.val) (fun _ a => a)).trans b
  have right : mass D ≤ Fintype.card W * (cost t r n 0 * N) := by
    let F (v : W) (x) := answer (w v) (H v) x ≠ w v ∧ good P ok x (answer (w v) (H v) x)
    have b := sum_le_card_nsmul univ (fun v => mass (F v)) (cost t r n 0 * N)
      (fun v _ => other_answer sep miss (w v) (H v))
    rw [card_univ,nsmul_eq_mul] at b
    exact (mass_union F (fun _ a => a)).trans b
  have pos : 0 < N := by unfold N; positivity
  apply le_of_mul_le_mul_right _ pos
  rw [one_mul,add_mul,mul_assoc,mul_assoc]
  rw [count_full] at split
  exact split.trans (add_le_add left right)

theorem cost_le (t r n h : ℕ) :
    cost t r n h ≤ (2^h*((2:ℝ)^n-1)+1) * (3/4)^(t-r-h-n-1) := by
  induction n generalizing h with
  | zero => simp [cost]
  | succ n ih =>
    rw [cost]
    have first : (3/4:ℝ)^(t-r-h-1) ≤ (3/4)^(t-r-h-(n+1)-1) :=
      pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
    have b := add_le_add (mul_le_mul_of_nonneg_left first (show 0 ≤ (2:ℝ)^h by positivity))
      (ih (h+1))
    rw [show t-r-(h+1)-n-1 = t-r-h-(n+1)-1 by omega] at b
    exact b.trans (by rw [pow_succ,pow_succ (2:ℝ) n]; exact le_of_eq (by ring))

theorem compact_bound (sep : Separate P) (miss : ∀ v i, ∃ c, ¬ ok v i c)
    (w : W → E) (H : W → Decoder P n r)
    (covers : ∀ x, ∃ v, good P ok x (answer (w v) (H v) x)) :
    1 ≤ (Fintype.card W : ℝ) * (2^n + 1) * (3/4)^(t-r-n-1) := by
  have num : ((univ.image w).card : ℝ) ≤ Fintype.card W := by
    exact_mod_cast (card_image_le.trans card_univ.le)
  have e : (3/4:ℝ)^t ≤ (3/4)^(t-r-n-1) :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
  have b := cost_le t r n 0
  simp only [pow_zero,one_mul,sub_add_cancel,tsub_zero] at b
  refine (cover sep miss w H covers).trans ?_
  refine (add_le_add (mul_le_mul num e (by positivity) (by positivity))
    (mul_le_mul_of_nonneg_left b (by positivity))).trans ?_
  exact le_of_eq (by ring)

#print axioms NameBits.cover
#print axioms NameBits.compact_bound
end
end NameBits
