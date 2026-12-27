import Digits
import Mathlib.Algebra.CharP.Lemmas

/-! Binary rows are identified with their support sets. -/
noncomputable section
namespace SpanSource
open Finset MvPolynomial
open scoped Classical

variable {F : Type} [Field F] {t d : ℕ}

def table (x : Part d t → F) (R : Finset (Fin d)) : F :=
  ∑ J, if J.val ⊆ R then x J else 0

def powerRow (t : ℕ) (v : Fin d → F) (a : F) (R : Finset (Fin d)) :=
  a * (1 + (∑ i ∈ R, v i) ^ (2^t-1 : ℕ))

theorem table_inj : Function.Injective (table (F := F) (d := d) (t := t)) := by
  intro x y h
  suffices ∀ k, ∀ J : Part d t, J.val.card = k → x J = y J by
    exact funext (fun J => this _ J rfl)
  intro k
  induction k using Nat.strong_induction_on with
  | h k ih =>
    intro J hJ
    have hR := congrFun h J.val
    unfold table at hR
    rw [← add_sum_erase _ _ (mem_univ J), ← add_sum_erase _ (fun T =>
      if (T : Part d t).val ⊆ J.val then y T else 0) (mem_univ J)] at hR
    have tail : ∑ T ∈ univ.erase J, (if T.val ⊆ J.val then x T else 0) =
        ∑ T ∈ univ.erase J, (if T.val ⊆ J.val then y T else 0) := by
      apply sum_congr rfl
      intro T hT
      split
      next sub =>
        have lt : T.val.card < J.val.card := by
          by_contra! bad
          exact (mem_erase.mp hT).1 (Subtype.ext (eq_of_subset_of_card_le sub bad))
        exact ih _ (lt.trans_eq hJ) T rfl
      next => rfl
    rw [tail,if_pos (Subset.refl _),if_pos (Subset.refl _)] at hR
    exact add_right_cancel hR

lemma digits_product (v : Fin d → F) (f : Fin t → Fin d) :
    eval v (monomial (digits f) 1) = ∏ j, v (f j) ^ (2^j.val : ℕ) := by
  rw [eval_monomial,one_mul,Finsupp.prod_fintype _ _ (fun _ => pow_zero _)]
  simp only [digits,Finsupp.finset_sum_apply,Finsupp.single_apply,← prod_pow_eq_pow_sum]
  rw [prod_comm]
  apply prod_congr rfl
  intro j _
  apply Eq.trans _ (Fintype.prod_ite_eq (f j) (fun i => v i ^ (2^j.val : ℕ)))
  apply prod_congr rfl
  intro i _
  by_cases h : f j = i <;> simp [h]

lemma grouped_rows (v : Fin d → F) (a : F) (R : Finset (Fin d)) :
    table (point (blocks (t := t)) v a) R =
    a * ∑ b : Term d t, if (part b).val ⊆ R then eval v (monomial (power b) 1) else 0 := by
  unfold table point blocks
  rw [← sum_fiberwise univ part, mul_sum]
  apply sum_congr rfl
  intro J _
  rw [eval_sum]
  split
  next h =>
    congr 1
    apply sum_congr rfl
    intro b hb
    rw [(mem_filter.mp hb).2, if_pos h]
  next h =>
    symm
    rw [sum_eq_zero, mul_zero]
    intro b hb
    rw [(mem_filter.mp hb).2,if_neg h]

variable [CharP F 2]

theorem powers_identity (t : ℕ) (v : Fin d → F) (R : Finset (Fin d)) :
    (∑ i ∈ R, v i) ^ (2^t-1 : ℕ) =
      ∑ f : Fin t → Fin d, if univ.image f ⊆ R then
        ∏ j, v (f j) ^ (2^j.val : ℕ) else 0 := by
  let r : Fin d → F := fun i => if i ∈ R then v i else 0
  have h : ∑ i ∈ R, v i = ∑ i, r i := by
    have he : univ.filter (fun i => i ∈ R) = R := by ext; simp
    exact he ▸ (sum_filter (s := univ) (fun i => i ∈ R) v)
  rw [h, ← powers_sum t, ← prod_pow_eq_pow_sum]
  simp_rw [sum_pow_char_pow 2]
  rw [Fintype.prod_sum (κ := fun _ : Fin t => Fin d)
    (fun j i => r i ^ (2^j.val : ℕ))]
  apply sum_congr rfl
  intro f _
  have hmem : univ.image f ⊆ R ↔ ∀ j, f j ∈ R := by simp [image_subset_iff]
  rw [if_congr hmem rfl rfl]
  trans ∏ j, if f j ∈ R then v (f j) ^ (2^j.val : ℕ) else 0
  · apply prod_congr rfl
    intro j _
    by_cases hj : f j ∈ R <;> simp [r,hj]
  rw [Fintype.prod_ite_zero]
  congr 1

theorem table_point (t : ℕ) (v : Fin d → F) (a : F) :
    table (point (blocks (t := t)) v a) = powerRow t v a := by
  funext R
  rw [grouped_rows,Fintype.sum_option,powerRow,powers_identity]
  simp only [part,power,empty_subset,if_true,eval_monomial,one_mul,Finsupp.prod_zero_index]
  congr 2
  apply sum_congr rfl
  intro f _
  split
  · simpa only [eval_monomial,one_mul] using digits_product v f
  · rfl

end SpanSource

#print axioms SpanSource.table_inj
#print axioms SpanSource.table_point
