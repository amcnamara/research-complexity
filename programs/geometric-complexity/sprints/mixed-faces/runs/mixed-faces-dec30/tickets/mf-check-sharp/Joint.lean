import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Joint finite bound. The extra factor in AM-GM carries the local
    charges and the dimension reserve for a row that survives all draws. -/
namespace Sharp
open Finset

variable {I J K : Type} [Fintype I] [Fintype J] [Fintype K]

lemma prod_mean (v : I → ℝ) (r : ℝ) (pos : 0 < r)
    (nn : ∀ i, 0 ≤ v i) (total : ∑ i, v i = Fintype.card I * r) :
    ∏ i, v i ≤ r ^ Fintype.card I := by
  have h : ∏ i, (v i / r) ≤ ∏ i, Real.exp (v i / r - 1) := by
    apply prod_le_prod (fun i _ => div_nonneg (nn i) pos.le)
    intro i _
    linarith [Real.add_one_le_exp (v i / r - 1)]
  rw [prod_div_distrib, prod_const, card_univ, ← Real.exp_sum,
    sum_sub_distrib, ← sum_div, total, mul_div_cancel_right₀ _ pos.ne',
    sum_const, card_univ, nsmul_eq_mul, mul_one, sub_self, Real.exp_zero] at h
  exact (div_le_one (pow_pos pos _)).mp h

theorem one_row (h : J → ℝ) (rangeH : ∀ j, h j ∈ Set.Icc (0 : ℝ) 1)
    (w r : ℝ) (hw : 0 ≤ w) (hr : 0 < r)
    (avg : (Fintype.card J + 1 : ℝ) * r = Fintype.card J + w) :
    (∏ j, (1 - h j)) * (w + ∑ j, h j) ≤ r ^ (Fintype.card J + 1) := by
  let v : Option J → ℝ := fun i => match i with
    | none => w + ∑ j, h j
    | some j => 1 - h j
  have nn : ∀ i, 0 ≤ v i := by
    rintro (_ | j)
    · exact add_nonneg hw (sum_nonneg fun j _ => (rangeH j).1)
    · exact sub_nonneg.mpr (rangeH j).2
  have tot : ∑ i, v i = Fintype.card (Option J) * r := by
    rw [Fintype.sum_option, Fintype.card_option, Nat.cast_add, Nat.cast_one, avg]
    change w + (∑ j, h j) + (∑ j, (1 - h j)) = _
    rw [sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul]
    ring
  have hb := prod_mean v r hr nn tot
  rw [Fintype.prod_option, Fintype.card_option, mul_comm] at hb
  exact hb

variable [DecidableEq J] [Nonempty K]

/-- Take I as lift rows, J as labels and K as independent side-word choices.
    The two pointwise assumptions are for the same surviving set. -/
theorem joint (h : I → J → ℝ) (miss : I → J → K → ℝ)
    (rangeH : ∀ i j, h i j ∈ Set.Icc (0 : ℝ) 1)
    (count : ∀ i j, (∑ k, miss i j k) = Fintype.card K * (1 - h i j))
    (a B w r : ℝ) (hw : 0 ≤ w) (hr : 0 < r)
    (avg : (Fintype.card J + 1 : ℝ) * r = Fintype.card J + w)
    (reserve : ∀ q : J → K, a ≤ ∑ i, ∏ j, miss i j (q j))
    (charges : ∀ q : J → K, B ≤ ∑ i, (∏ j, miss i j (q j)) * (∑ j, h i j)) :
    w * a + B ≤ Fintype.card I * r ^ (Fintype.card J + 1) := by
  let N : ℝ := Fintype.card (J → K)
  have hn : 0 < N := by unfold N; exact_mod_cast Fintype.card_pos
  let row (q : J → K) (i : I) := (∏ j, miss i j (q j)) * (w + ∑ j, h i j)
  have lower (q : J → K) : w * a + B ≤ ∑ i, row q i := by
    have hq := add_le_add (mul_le_mul_of_nonneg_left (reserve q) hw) (charges q)
    rw [mul_sum, ← sum_add_distrib] at hq
    apply hq.trans_eq
    exact sum_congr rfl fun i _ => by unfold row; ring
  have upper (i : I) : (∑ q, row q i) ≤ N * r ^ (Fintype.card J + 1) := by
    unfold row
    rw [← sum_mul, ← Fintype.prod_sum (κ := fun _ : J => K) (miss i)]
    simp_rw [count]
    rw [prod_mul_distrib, prod_const, card_univ, mul_assoc]
    have ne : (Fintype.card K : ℝ) ^ Fintype.card J = N := by
      unfold N
      rw [Fintype.card_fun, Nat.cast_pow]
    rw [ne]
    exact mul_le_mul_of_nonneg_left (one_row _ (rangeH i) w r hw hr avg) hn.le
  have combined := sum_le_sum (s := univ) fun q _ => lower q
  rw [sum_comm] at combined
  have bound := combined.trans (sum_le_sum fun i _ => upper i)
  rw [sum_const, sum_const, card_univ, card_univ, nsmul_eq_mul, nsmul_eq_mul] at bound
  apply le_of_mul_le_mul_left _ hn
  apply bound.trans_eq
  ring

#print axioms one_row
#print axioms joint
end Sharp
