import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
open Finset Real

namespace CornerCheck
variable {I : Type} [Fintype I] [DecidableEq I]

/-- A and B are the two directions of disagreement. After interchanging
    probes if necessary, A is the larger one. -/
theorem select (A B : Finset I) (dis : Disjoint A B) (h : B.card ≤ A.card) :
    ∃ S : Finset I, S.card = (Fintype.card I + 1)/2 ∧ Disjoint S B ∧
      A.card + B.card ≤ 2 * (S ∩ A).card := by
  have n := Finset.card_le_univ (A ∪ B)
  rw [Finset.card_union_of_disjoint dis] at n
  let l := (Fintype.card I + 1)/2
  by_cases small : A.card ≤ l
  · have sub : A ⊆ Bᶜ := fun _ ha => mem_compl.mpr (Finset.disjoint_left.mp dis ha)
    have size : l ≤ (Bᶜ).card := by
      rw [Finset.card_compl]
      dsimp [l]
      omega
    obtain ⟨S, left, right, eq⟩ := Finset.exists_subsuperset_card_eq sub small size
    refine ⟨S, eq, Finset.disjoint_left.mpr (fun _ hs => mem_compl.mp (right hs)), ?_⟩
    rw [Finset.inter_eq_right.mpr left]
    omega
  · obtain ⟨S, _, sub, eq⟩ := Finset.exists_subsuperset_card_eq (Finset.empty_subset A)
      (show (∅ : Finset I).card ≤ l by simp) (le_of_not_ge small)
    refine ⟨S, eq, Disjoint.mono_left sub dis, ?_⟩
    rw [Finset.inter_eq_left.mpr sub, eq]
    dsimp [l]
    omega

/-- On a suitable middle-weight column, the difference of the two
    evaluations is at least the Hamming distance in absolute value. -/
theorem probe (A B : Finset I) (dis : Disjoint A B) :
    ∃ S : Finset I, S.card = (Fintype.card I + 1)/2 ∧
      (A.card:ℝ) + B.card ≤ |∑ i ∈ S, ((if i ∈ A then (2:ℝ) else 0) -
                                      (if i ∈ B then (2:ℝ) else 0))| := by
  have e (S T : Finset I) :
      (∑ i ∈ S, (if i ∈ T then (2:ℝ) else 0)) = ((S ∩ T).card:ℝ)*2 := by
    rw [Finset.sum_ite_mem S T (fun _ => (2:ℝ)), Finset.sum_const, nsmul_eq_mul]
  rcases le_total B.card A.card with h | h
  · obtain ⟨S, eq, hd, lg⟩ := select A B dis h
    refine ⟨S, eq, ?_⟩
    rw [sum_sub_distrib, e, e, Finset.disjoint_iff_inter_eq_empty.mp hd, card_empty,
      Nat.cast_zero, zero_mul, sub_zero, abs_of_nonneg (by positivity)]
    rw [mul_comm]
    exact_mod_cast lg
  · obtain ⟨S, eq, hd, lg⟩ := select B A dis.symm h
    refine ⟨S, eq, ?_⟩
    rw [sum_sub_distrib, e, e, Finset.disjoint_iff_inter_eq_empty.mp hd, card_empty,
      Nat.cast_zero, zero_mul, zero_sub, abs_neg, abs_of_nonneg (by positivity)]
    rw [mul_comm, add_comm]
    exact_mod_cast lg

omit [DecidableEq I] in
/-- w are nonnegative masses for the chosen word. err is zero on
    retained factors and equal to w on discarded ones. -/
theorem diameter (w err score : I → ℝ) (m n d : ℝ) (hm : m ≤ 2*n)
    (pos : ∀ i, 0 ≤ w i) (ep : ∀ i, 0 ≤ err i) (hd : 0 ≤ d)
    (mass : ∑ i, w i = m) (cut : ∑ i, err i ≤ 1/32)
    (piece : ∀ i, |score i| ≤ 1/8 ∨ (err i = w i ∧ |score i| ≤ 2*d))
    (readout : d ≤ |∑ i, w i * score i|) :
    d ≤ 4*n/15 := by
  have e : ∑ i, |w i * score i| ≤ ∑ i, (w i * (1/8) + err i * (2*d)) := by
    apply sum_le_sum
    intro i _
    rw [abs_mul, abs_of_nonneg (pos i)]
    rcases piece i with h | ⟨eq, h⟩
    · exact (mul_le_mul_of_nonneg_left h (pos i)).trans
        (le_add_of_nonneg_right (mul_nonneg (ep i) (by positivity)))
    · rw [eq]
      exact (mul_le_mul_of_nonneg_left h (pos i)).trans
        (le_add_of_nonneg_left (mul_nonneg (pos i) (by norm_num)))
  rw [sum_add_distrib, ← sum_mul, ← sum_mul, mass] at e
  have bound := (readout.trans (Finset.abs_sum_le_sum_abs _ _)).trans e
  linarith [mul_le_mul_of_nonneg_right cut hd]

#print axioms probe
#print axioms diameter
end CornerCheck
