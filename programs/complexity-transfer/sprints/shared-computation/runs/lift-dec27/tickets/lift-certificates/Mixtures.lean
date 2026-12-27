import Agreement
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.BigOperators.Fin

/-! Finite, integer-weight version of the four-symbol mixture.
At each step allocate four distinct letters, including all saturated ones. -/
namespace Posterior
open Finset

variable {I T : Type} [DecidableEq T] [Fintype T]

theorem decompose (n : ℕ) (w : T → ℕ)
    (total : ∑ x, w x = 4*n) (cap : ∀ x, w x ≤ n) :
    ∃ S : Fin n → Finset T, (∀ j, (S j).card = 4) ∧
      ∀ x, (∑ j, if x ∈ S j then 1 else 0) = w x := by
  induction n generalizing w with
  | zero =>
    refine ⟨fun _ => ∅,fun j => Fin.elim0 j,fun x => ?_⟩
    simp [Nat.eq_zero_of_le_zero (cap x)]
  | succ n ih =>
    let hi := univ.filter (fun x => w x = n+1)
    let pos := univ.filter (fun x => 0 < w x)
    have hh : hi.card ≤ 4 := by
      apply Nat.le_of_mul_le_mul_right _ (Nat.succ_pos n)
      rw [← total, ← sum_const_nat (s := hi) (f := w) (fun _ h => (mem_filter.mp h).2)]
      exact sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun _ _ _ => Nat.zero_le _)
    have hp : 4 ≤ pos.card := by
      apply Nat.le_of_mul_le_mul_right _ (Nat.succ_pos n)
      have eq : ∑ x ∈ pos, w x = ∑ x, w x := by
        apply sum_subset (subset_univ _)
        intro x hx hn
        exact Nat.eq_zero_of_not_pos (fun h => hn (mem_filter.mpr ⟨hx,h⟩))
      rw [← total, ← eq, ← sum_const_nat (s := pos) (f := fun _ => n+1) (fun _ _ => rfl)]
      exact sum_le_sum fun x _ => cap x
    have sub : hi ⊆ pos := by
      intro x hx
      exact mem_filter.mpr ⟨mem_univ _, by rw [(mem_filter.mp hx).2]; exact Nat.succ_pos _⟩
    obtain ⟨S,hs,sp,c⟩ := exists_subsuperset_card_eq sub hh hp
    let v := fun x => w x - (if x ∈ S then 1 else 0)
    have add (x) : (if x ∈ S then 1 else 0) + v x = w x := by
      unfold v
      split
      · rename_i mem
        have : 0 < w x := (mem_filter.mp (sp mem)).2
        omega
      · simp
    have vs : ∑ x, v x = 4*n := by
      have eq := sum_congr (s₁ := univ) (s₂ := univ) rfl (fun x _ => add x)
      rw [sum_add_distrib,sum_boole,total] at eq
      simp [c] at eq
      omega
    have vc (x) : v x ≤ n := by
      have := cap x
      have a := add x
      by_cases h : w x = n+1
      · have hem : x ∈ S := hs (mem_filter.mpr ⟨mem_univ _,h⟩)
        rw [if_pos hem] at a
        omega
      · omega
    obtain ⟨U,hu,eq⟩ := ih v vs vc
    refine ⟨Fin.cons S U,?_,?_⟩
    · intro j
      cases j using Fin.cases with
      | zero => simpa using c
      | succ j => simpa using hu j
    · intro x
      rw [Fin.sum_univ_succ]
      simp only [Fin.cons_zero,Fin.cons_succ,eq,add]

variable [Fintype I] [DecidableEq I] {A : Finset (I → T)} {k : ℕ}

omit [Fintype T] in
lemma onBox (h : Intersects A k) (S : I → Finset T) (size : ∀ i, (S i).card = 4) :
    2^k * (∑ x ∈ A, ∏ i, (if x i ∈ S i then 1 else 0 : ℕ)) ≤ 4^Fintype.card I := by
  classical
  let e (i) : Fin 4 ≃ ↥(S i) := Fintype.equivOfCardEq (by simp [size])
  let f (z : Letter I) : I → T := fun i => e i (z i)
  let B := univ.filter fun z => f z ∈ A
  have hb : Intersects B k := by
    intro x hx y hy
    apply (h _ (mem_filter.mp hx).2 _ (mem_filter.mp hy).2).trans
    apply card_le_card
    intro i hi
    exact mem_filter.mpr ⟨mem_univ _,(e i).injective (Subtype.ext (mem_filter.mp hi).2)⟩
  have sub : (A.filter fun x => ∀ i, x i ∈ S i) ⊆ B.image f := by
    intro x hx
    obtain ⟨xa,xs⟩ := mem_filter.mp hx
    let z := fun i => (e i).symm ⟨x i,xs i⟩
    have eq : f z = x := by funext i; simp [f,z]
    exact mem_image.mpr ⟨z,mem_filter.mpr ⟨mem_univ _,eq.symm ▸ xa⟩,eq⟩
  simp only [prod_ite_zero,prod_const_one,mem_univ,true_implies,sum_boole,Nat.cast_id]
  exact (Nat.mul_le_mul_left _ ((card_le_card sub).trans card_image_le)).trans (four B hb)

/-- The product weights need not be equal in different positions. -/
theorem weighted (h : Intersects A k) (w : I → T → ℕ)
    (cap : ∀ i x, 4*w i x ≤ ∑ y, w i y) :
    2^k * (∑ x ∈ A, ∏ i, w i (x i)) ≤ ∏ i, ∑ y, w i y := by
  let n := fun i => ∑ y, w i y
  have dec (i) := decompose (n i) (fun x => 4*w i x) (by simp [n,mul_sum]) (cap i)
  choose S size eq using dec
  let D := (i : I) → Fin (n i)
  have sumEq : ∑ u : D, ∑ x ∈ A, ∏ i, (if x i ∈ S i (u i) then 1 else 0 : ℕ) =
      4^Fintype.card I * ∑ x ∈ A, ∏ i, w i (x i) := by
    rw [sum_comm,mul_sum]
    apply sum_congr rfl
    intro x _
    rw [← Fintype.prod_sum (fun (i : I) (j : Fin (n i)) => if x i ∈ S i j then 1 else 0)]
    simp only [eq,prod_mul_distrib,prod_const,card_univ]
  have all := sum_le_sum (s := univ) (fun (u : D) _ =>
    onBox h (fun i => S i (u i)) (fun i => size i (u i)))
  rw [← mul_sum,sumEq,sum_const_nat (fun _ _ => rfl),card_univ] at all
  have count : Fintype.card D = ∏ i, ∑ y, w i y := by simp [D,Fintype.card_pi,n]
  rw [count,mul_left_comm,mul_comm _ (4^_)] at all
  exact Nat.le_of_mul_le_mul_left all (by positivity)

#print axioms weighted
end Posterior
