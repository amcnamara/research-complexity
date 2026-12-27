import Rows

/-! A uniform pair of bits denotes a fixed value when equal and a free
bit otherwise. One-coordinate expansion bounds the hit probability
for any event, without hypercontractivity. -/
namespace Localize
open Finset

abbrev Cell := Bool × Bool
abbrev Restr (T : Type) := T → Cell

variable {T : Type} [Fintype T] [DecidableEq T]

def Allows (p : Cell) (b : Bool) : Prop := p.1 = b ∨ p.2 = b

def Compatible (J : Finset T) (ρ : Restr T) (x : Word T) : Prop :=
  ∀ i, if i ∈ J then Allows (ρ i) (x i) else ρ i = (x i,x i)

noncomputable def hit (J : Finset T) (A : Finset (Word T)) : Finset (Restr T) := by
  classical
  exact univ.filter fun ρ => ∃ x ∈ A, Compatible J ρ x

lemma mem_hit {J : Finset T} {A : Finset (Word T)} {ρ : Restr T} :
    ρ ∈ hit J A ↔ ∃ x ∈ A, Compatible J ρ x := by
  classical
  simp [hit]

/-- On expanding i, the two mixed slices each contain a translated
copy of either old slice. Equal pairs retain their old slice. -/
lemma copies {J : Finset T} {i : T} (hi : i ∉ J) (A : Finset (Word T))
    (b : Bool) (p : Cell) (ok : Allows p b) :
    (hit J (A.filter fun x => x i = b)).card ≤
      ((hit (insert i J) A).filter fun ρ => ρ i = p).card := by
  have constant {ρ : Restr T} (h : ρ ∈ hit J (A.filter fun x => x i = b)) :
      ρ i = (b,b) := by
    obtain ⟨x,hx,c⟩ := mem_hit.mp h
    simpa [hi,(mem_filter.mp hx).2] using c i
  apply card_le_card_of_injOn (fun ρ => Function.update ρ i p)
  · intro ρ h
    obtain ⟨x,hx,c⟩ := mem_hit.mp h
    obtain ⟨xa,xb⟩ := mem_filter.mp hx
    refine mem_filter.mpr ⟨mem_hit.mpr ⟨x,xa,?_⟩,by simp⟩
    intro j
    by_cases e : j = i
    · subst j
      simpa [xb] using ok
    · simpa [e] using c j
  · intro ρ hr σ hs eq
    funext j
    by_cases e : j = i
    · subst j
      exact (constant hr).trans (constant hs).symm
    · simpa [e] using congrFun eq j

private lemma twoSlices {a b c : ℚ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hle : 3*a + b ≤ c) (order : b ≤ a) : 8*(a^2+b^2) ≤ c^2 := by
  have bound := pow_le_pow_left₀ (by linarith : 0 ≤ 3*a + b) hle 2
  have plus := mul_nonneg (sub_nonneg.mpr order) (show 0 ≤ a+7*b by linarith)
  linarith only [plus,bound]

theorem expand (J : Finset T) (A : Finset (Word T)) :
    (A.card : ℚ) * 8^J.card ≤ ((hit J A).card : ℚ)^2 := by
  induction J using Finset.induction_on generalizing A with
  | empty =>
    have oneCopy : A.card ≤ (hit ∅ A).card := by
      apply card_le_card_of_injOn (fun x i => (x i,x i))
      · intro x hx
        exact mem_hit.mpr ⟨x,hx,by simp [Compatible]⟩
      · intro x _ y _ eq
        funext i
        exact congrArg Prod.fst (congrFun eq i)
    have sq : A.card ≤ A.card^2 := by
      rw [sq]
      exact Nat.le_mul_self _
    rw [card_empty,pow_zero,mul_one]
    exact_mod_cast sq.trans (Nat.pow_le_pow_left oneCopy 2)
  | @insert i J hi ih =>
    let D := fun b => A.filter fun x => x i = b
    let H := hit (insert i J) A
    have split : A.card = (D true).card + (D false).card := by
      have hh := card_eq_sum_card_fiberwise (s := A) (f := fun x => x i)
        (t := univ) (fun _ _ => mem_univ _)
      rw [Fintype.sum_bool] at hh
      exact hh
    have pieces := card_eq_sum_card_fiberwise (s := H) (f := fun ρ => ρ i)
      (t := univ) (fun _ _ => mem_univ _)
    simp only [Fintype.sum_prod_type, Fintype.sum_bool] at pieces
    have bounds (b : Bool) :
        (hit J (D true)).card + (hit J (D false)).card + 2*(hit J (D b)).card ≤ H.card := by
      have tt := copies hi A true (true,true) (.inl rfl)
      have ff := copies hi A false (false,false) (.inl rfl)
      have tf := copies hi A b (true,false) (by cases b <;> simp [Allows])
      have ft := copies hi A b (false,true) (by cases b <;> simp [Allows])
      unfold H D at *
      omega
    let a : ℚ := (hit J (D true)).card
    let b : ℚ := (hit J (D false)).card
    have na : 0 ≤ a := Nat.cast_nonneg _
    have nb : 0 ≤ b := Nat.cast_nonneg _
    have h₁ : a + b + 2*a ≤ (H.card : ℚ) := by unfold a b; exact_mod_cast bounds true
    have h₂ : a + b + 2*b ≤ (H.card : ℚ) := by unfold a b; exact_mod_cast bounds false
    have sq : 8*(a^2+b^2) ≤ (H.card : ℚ)^2 := by
      rcases le_total b a with le | le
      · exact twoSlices na nb (by linarith) le
      · rw [add_comm]
        exact twoSlices nb na (by linarith) le
    rw [card_insert_of_not_mem hi,pow_succ,split,Nat.cast_add]
    apply le_trans _ sq
    have upper := add_le_add (ih (D true)) (ih (D false))
    unfold a b
    linarith only [upper]

theorem hitMass (A : Finset (Word T)) : mass A ≤ mass (hit univ A)^2 := by
  have eq : (Fintype.card (Restr T) : ℚ)^2 =
      (Fintype.card (Word T) : ℚ) * 8^(Fintype.card T) := by
    simp only [Restr, Word, Cell, Fintype.card_fun, Fintype.card_prod, Fintype.card_bool,
      Nat.cast_pow, Nat.cast_mul, Nat.cast_ofNat]
    rw [← pow_mul, Nat.mul_comm, pow_mul, ← mul_pow]
    norm_num
  have pos : 0 < (Fintype.card (Word T) : ℚ) := by exact_mod_cast Fintype.card_pos
  have pos' : 0 < (Fintype.card (Restr T) : ℚ) := by exact_mod_cast Fintype.card_pos
  have card := expand univ A
  rw [card_univ] at card
  unfold mass
  rw [← div_eq_mul_inv, ← div_eq_mul_inv, div_pow, div_le_div_iff₀ pos (pow_pos pos' 2), eq,
    mul_left_comm, mul_comm ((↑(hit univ A).card : ℚ)^2)]
  exact mul_le_mul_of_nonneg_left card pos.le

#print axioms hitMass
end Localize
