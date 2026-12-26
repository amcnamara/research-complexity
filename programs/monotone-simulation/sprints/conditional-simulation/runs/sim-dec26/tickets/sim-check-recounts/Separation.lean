import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Positive pair differences from an arbitrary weighted test guarantee.
The factor here is (1 + g/2) to the negative test gap. The estimate
does not require a separate bound on the negative tail.
-/
namespace RecountCheck

open Real

variable {A P : Type*} [Fintype P] {g : ℝ}

lemma factor (hg : 0 < g) {b : ℝ} (hb : b = -1 ∨ b = 0 ∨ b = 1) :
    exp (-(log (1 + g/2)) * b) ≤ 1 + g^2/4 - g/2 * b := by
  have ha : 0 < 1 + g/2 := by linarith
  rcases hb with rfl | rfl | rfl
  · rw [mul_neg_one, neg_neg, exp_log ha]
    nlinarith [sq_nonneg g]
  · rw [mul_zero, exp_zero]
    nlinarith [sq_nonneg g]
  · rw [mul_one, exp_neg, exp_log ha, inv_le_iff_one_le_mul₀ ha]
    nlinarith [show 0 ≤ g^2 * g from mul_nonneg (sq_nonneg _) hg.le]

noncomputable def charge (g : ℝ) (d : A → P → ℝ) (xs : List A) (p : P) :=
  exp (-(log (1 + g/2)) * (xs.map fun a => d a p).sum)

lemma step (hg : 0 < g) (d : A → P → ℝ)
    (hd : ∀ a p, d a p = -1 ∨ d a p = 0 ∨ d a p = 1)
    (xs : List A) (a : A)
    (ha : g * ∑ p, charge g d xs p ≤ ∑ p, charge g d xs p * d a p) :
    ∑ p, charge g d (a :: xs) p ≤ exp (-(g^2/4)) * ∑ p, charge g d xs p := by
  have hn : 0 ≤ ∑ p, charge g d xs p :=
    Finset.sum_nonneg fun _ _ => (exp_pos _).le
  calc
    _ ≤ ∑ p, ((1 + g^2/4) * charge g d xs p - g/2 * (charge g d xs p * d a p)) := by
      refine Finset.sum_le_sum fun p _ => ?_
      have hv : 0 < charge g d xs p := exp_pos _
      rw [show charge g d (a :: xs) p =
          exp (-(log (1 + g/2)) * d a p) * charge g d xs p by
            simp only [charge, List.map_cons, List.sum_cons, mul_add, exp_add]]
      exact (mul_le_mul_of_nonneg_right (factor hg (hd a p)) hv.le).trans_eq (by ring)
    _ ≤ (1 - g^2/4) * ∑ p, charge g d xs p := by
      rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
      nlinarith [mul_le_mul_of_nonneg_left ha hg.le]
    _ ≤ _ := mul_le_mul_of_nonneg_right (by linarith [Real.add_one_le_exp (-(g^2/4))]) hn

theorem separate (hg : 0 < g) (d : A → P → ℝ)
    (hd : ∀ a p, d a p = -1 ∨ d a p = 0 ∨ d a p = 1)
    (weak : ∀ w : P → ℝ, (∀ p, 0 < w p) → ∃ a, g * ∑ p, w p ≤ ∑ p, w p * d a p)
    (m T : ℕ) (hc : Fintype.card P ≤ 2 ^ (2*m))
    (ht : 8 * ((m : ℝ) + 1) / g^2 ≤ T) :
    ∃ xs : List A, xs.length = T ∧ ∀ p, 0 < (xs.map fun a => d a p).sum := by
  have iterate (t : ℕ) : ∃ xs : List A, xs.length = t ∧
      ∑ p, charge g d xs p ≤ exp (2 * (m : ℝ) - t * (g^2/4)) := by
    induction t with
    | zero =>
      refine ⟨[], rfl, ?_⟩
      simp only [charge, List.map_nil, List.sum_nil, mul_zero, exp_zero,
        Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one, Nat.cast_zero,
        zero_mul, sub_zero]
      have hx : (Fintype.card P : ℝ) ≤ 2 ^ (2*m) := by exact_mod_cast hc
      apply hx.trans
      have h2 : (2 : ℝ) ≤ exp 1 := by linarith [Real.add_one_le_exp 1]
      apply (pow_le_pow_left₀ (by norm_num) h2 (2*m)).trans_eq
      rw [← Real.exp_nat_mul]
      norm_num
    | succ t ih =>
      obtain ⟨xs, hx, hs⟩ := ih
      obtain ⟨a, ha⟩ := weak (charge g d xs) (fun _ => exp_pos _)
      refine ⟨a :: xs, by simp [hx], (step hg d hd xs a ha).trans ?_⟩
      apply (mul_le_mul_of_nonneg_left hs (exp_pos (-(g^2/4))).le).trans_eq
      rw [← exp_add, Nat.cast_succ]
      congr 1
      ring
  obtain ⟨xs, hx, hs⟩ := iterate T
  have hn := (div_le_iff₀ (sq_pos_of_pos hg)).mp ht
  have small : ∑ p, charge g d xs p < 1 :=
    hs.trans_lt (Real.exp_lt_one_iff.mpr (by linarith))
  refine ⟨xs, hx, fun p => ?_⟩
  have hp : charge g d xs p < 1 :=
    (Finset.single_le_sum (f := charge g d xs) (fun _ _ => (exp_pos _).le)
      (Finset.mem_univ p)).trans_lt small
  have neg := Real.exp_lt_one_iff.mp hp
  by_contra! h
  exact (not_le.mpr neg) (mul_nonneg_of_nonpos_of_nonpos
    (neg_nonpos.mpr (Real.log_nonneg (by linarith))) h)

#print axioms factor
#print axioms step
#print axioms separate

end RecountCheck
