import Tails

/-! A fixed history is closed under replacements on fresh positions.
Conditioning on the outside of a table mask gives the same property.
Use integer weights for the masked menu bound. -/
namespace RareTransition
open Finset
variable {I P : Type} [Fintype P] [DecidableEq P]

/-- Fibre count for a set of full words, given that fresh coordinates can
be changed freely. The values of the other bits may be constrained. -/
theorem fresh (A : Finset (Word I)) (f : P → I) (hf : Function.Injective f)
    (free : ∀ x ∈ A, ∀ y : Word I, (∀ i, i ∉ Set.range f → y i = x i) → y ∈ A)
    (x : Word P) :
    (A.filter fun y => y ∘ f = x).card * 2^Fintype.card P ≤ A.card := by
  classical
  let fibre := fun a => A.filter fun y => y ∘ f = a
  have eq (a : Word P) : (fibre x).card ≤ (fibre a).card := by
    let update := fun y : Word I => Function.extend f a y
    have outside (y : Word I) (i) (hi : i ∉ Set.range f) : update y i = y i := by
      simp [update,Function.extend,hi,show ¬∃ p, f p = i from hi]
    apply card_le_card_of_injOn update
    · intro y hy
      exact mem_filter.mpr ⟨free y (mem_filter.mp hy).1 _ (outside y),
        funext (fun p => hf.extend_apply a y p)⟩
    intro y hy z hz e
    funext i
    by_cases hi : i ∈ Set.range f
    · obtain ⟨p,rfl⟩ := hi
      exact congrFun ((mem_filter.mp hy).2.trans (mem_filter.mp hz).2.symm) p
    exact (outside y i hi).symm.trans ((congrFun e i).trans (outside z i hi))
  have count := sum_le_sum (s := (univ : Finset (Word P))) (fun a _ => eq a)
  rw [card_eq_sum_card_fiberwise (s := A) (f := fun y => y ∘ f) (t := univ)
    (fun _ _ => mem_univ _)]
  simpa [fibre,Word,Fintype.card_fun,mul_comm] using count

def correct (g a : Word P) := (univ.filter fun p => a p = g p).card

theorem partition_weight (g : Word P) :
    ∑ a : Word P, 2^correct g a = 3^Fintype.card P := by
  have h := Fintype.prod_sum (κ := fun _ : P => Bool)
    (fun p b => if b = g p then (2:ℕ) else 1)
  have one (p : P) : (∑ b : Bool, if b = g p then (2:ℕ) else 1) = 3 := by
    cases hg : g p <;> simp
  simp_rw [one] at h
  rw [prod_const,card_univ] at h
  rw [h]
  refine sum_congr rfl fun a _ => ?_
  simp [prod_ite,correct]

theorem small_errors (g : Word P) (b : ℕ) :
    (univ.filter fun a : Word P =>
      4*(Fintype.card P - correct g a) + 4*b ≤ Fintype.card P).card * 2^b ≤
      2^Fintype.card P := by
  let r := Fintype.card P
  let S := univ.filter fun a : Word P => 4*(r - correct g a) + 4*b ≤ r
  have single (a) (ha : a ∈ S) : 2^b * 3^r ≤ 2^r * 2^correct g a := by
    have lo := (mem_filter.mp ha).2
    apply (Nat.pow_le_pow_iff_left (show 4 ≠ 0 by decide)).mp
    rw [mul_pow,mul_pow,← pow_mul,← pow_mul 3,mul_comm r 4,pow_mul 3,
        ← pow_mul 2,← pow_mul 2,← pow_add 2]
    calc
      _ ≤ 2^(b*4) * (2^7)^r :=
        Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by decide) _)
      _ ≤ _ := by
        rw [← pow_mul,← pow_add]
        exact Nat.pow_le_pow_right (by decide) (by omega)
  have sum := (sum_le_sum single).trans
    (sum_le_sum_of_subset (subset_univ S))
  rw [sum_const,nsmul_eq_mul,Nat.cast_id,← mul_sum,partition_weight,← mul_assoc] at sum
  exact Nat.le_of_mul_le_mul_right sum (by positivity)

/-- Apply the counting bound on a single outside fibre. -/
theorem menu_entry [DecidableEq I] [Fintype I] (A : Finset (Word I))
    (f : P → I) (hf : Function.Injective f)
    (free : ∀ x ∈ A, ∀ y : Word I, (∀ i, i ∉ Set.range f → y i = x i) → y ∈ A)
    (g : Word P) (b : ℕ) :
    (A.filter fun y => 4*(Fintype.card P - correct g (y ∘ f)) + 4*b ≤ Fintype.card P).card
      * 2^b ≤ A.card := by
  let U := univ.filter fun a : Word P =>
    4*(Fintype.card P - correct g a) + 4*b ≤ Fintype.card P
  let T := A.filter fun y => 4*(Fintype.card P - correct g (y ∘ f)) + 4*b ≤ Fintype.card P
  have first : T.card * 2^Fintype.card P ≤ U.card * A.card := by
    have maps : Set.MapsTo (fun y : Word I => y ∘ f) ↑T ↑U :=
      fun _ h => mem_filter.mpr ⟨mem_univ _,(mem_filter.mp h).2⟩
    rw [card_eq_sum_card_fiberwise maps,sum_mul]
    refine (sum_le_card_nsmul _ _ A.card ?_).trans_eq (by simp)
    intro a _
    exact (Nat.mul_le_mul_right _ (card_le_card (filter_subset_filter _
      (show T ⊆ A from filter_subset _ _)))).trans (fresh A f hf free a)
  apply Nat.le_of_mul_le_mul_right (c := 2^Fintype.card P) _ (by positivity)
  calc
    _ = (T.card * 2^Fintype.card P) * 2^b := by unfold T; ring
    _ ≤ (U.card * A.card) * 2^b := Nat.mul_le_mul_right _ first
    _ = A.card * (U.card * 2^b) := by ring
    _ ≤ _ := Nat.mul_le_mul_left _ (small_errors g b)

#print axioms fresh
#print axioms menu_entry
end RareTransition
