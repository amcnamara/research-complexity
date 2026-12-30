import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! An adaptive cut in a finite chain. The random observation may choose
both a chain and a level. Only the chain enters the entropy. -/
namespace WeakOrder
noncomputable section
open Real Finset

variable {I A : Type*} [Fintype I] [Fintype A]

/-- For a fixed level, the prior is a product and a selector hits with
probability u_i/2. The mass u_i uses the uniform subset without the star. -/
theorem fixedLevel [DecidableEq I] (p hit : I → A → ℝ) (u : I → ℝ)
    (prob : ∀ i, ∑ a, p i a = 1) (pos : ∀ i a, 0 ≤ p i a)
    (indicator : ∀ i a, hit i a = 0 ∨ hit i a = 1)
    (chance : ∀ i, ∑ a, p i a * hit i a = u i / 2) :
    (∑ x : I → A, (∏ i, p i (x i)) * exp (-log 2 * ∑ i, hit i (x i))) ≤
      exp (-(∑ i, u i)/4) := by
  have h (i : I) : (∑ a, p i a * exp (-log 2 * hit i a)) ≤ exp (-u i/4) := by
    calc
      _ = ∑ a, (p i a - p i a * hit i a / 2) := by
        apply sum_congr rfl
        intro a _
        rcases indicator i a with e|e
        · simp [e]
        · rw [e, mul_one, exp_neg, exp_log (by norm_num : (0:ℝ) < 2)]
          ring
      _ = 1 - u i/4 := by
        rw [sum_sub_distrib, prob]
        simp only [div_eq_mul_inv, ← sum_mul, chance]
        ring
      _ ≤ _ := by linarith only [add_one_le_exp (-u i/4)]
  have H := prod_le_prod (s := univ)
    (fun i _ => sum_nonneg fun a _ => mul_nonneg (pos i a) (exp_pos _).le) (fun i _ => h i)
  rw [Fintype.prod_sum, ← exp_sum] at H
  simp only [div_eq_mul_inv, ← sum_mul, sum_neg_distrib] at H ⊢
  simp only [prod_mul_distrib, ← exp_sum, ← mul_sum] at H
  exact H

/-- Increment of the running majorant in expectation. -/
theorem increment (a b : ℝ) (pa : 0 < a) (ab : a ≤ b) :
    (b-a)*(1/b^2) ≤ 1/a - 1/b := by
  have pb := pa.trans_le ab
  field_simp
  apply div_le_div_of_nonneg_left (sub_nonneg.mpr ab) (mul_pos pa pb)
  rw [sq]
  exact mul_le_mul_of_nonneg_right ab pb.le

def cover (s : ℕ → ℝ) (y : A → ℕ → ℝ) (n : ℕ) (a : A) :=
  1 + ∑ i ∈ range n, (s (i+1) - s i) * y a (i+1)

omit [Fintype A] in
theorem dominates (s : ℕ → ℝ) (y : A → ℕ → ℝ) (n : ℕ) (a : A)
    (s0 : s 0 = 1) (sm : Monotone s) (sy : y a 0 = 1)
    (ym : Antitone (y a)) (py : ∀ i, 0 ≤ y a i)
    (k : ℕ) (hk : k ≤ n) : s k * y a k ≤ cover s y n a := by
  have aux : ∀ i, s i * y a i ≤ cover s y i a := by
    intro i
    induction i with
    | zero => simp [s0, sy, cover]
    | succ i ih =>
      have nn : 0 ≤ s i := by linarith [sm (Nat.zero_le i)]
      have e := mul_le_mul_of_nonneg_left (ym (Nat.le_succ i)) nn
      unfold cover at *
      rw [sum_range_succ]
      linarith
  exact (aux k).trans (add_le_add_left (sum_le_sum_of_subset_of_nonneg
    (range_mono hk) fun i _ _ => mul_nonneg (sub_nonneg.mpr (sm (Nat.le_succ i))) (py (i+1))) 1)

theorem coverMean (p : A → ℝ) (s : ℕ → ℝ) (y : A → ℕ → ℝ)
    (prob : ∑ a, p a = 1) (s0 : s 0 = 1) (sm : Monotone s)
    (level : ∀ i, (∑ a, p a * y a i) ≤ 1/(s i)^2) (n : ℕ) :
    (∑ a, p a * cover s y n a) ≤ 2 - 1 / s n := by
  induction n with
  | zero => simp [cover, prob, s0]; norm_num
  | succ n ih =>
    have e (a : A) : p a * cover s y (n+1) a =
        p a * cover s y n a + (s (n+1)-s n) * (p a * y a (n+1)) := by
      unfold cover
      rw [sum_range_succ]
      ring
    have pos : 0 < s n := by linarith [sm (Nat.zero_le n)]
    simp only [e, sum_add_distrib, ← mul_sum]
    have step := (mul_le_mul_of_nonneg_left (level (n+1))
      (sub_nonneg.mpr (sm (Nat.le_succ n)))).trans (increment _ _ pos (sm (Nat.le_succ n)))
    linarith only [ih, step]

#print axioms fixedLevel
#print axioms increment
#print axioms dominates
#print axioms coverMean

variable {W : Type*} [DecidableEq W]

def classMass (p : A → ℝ) (w : A → W) (a : A) :=
  ∑ b ∈ univ.filter (fun b => w b = w a), p b

/-- Deterministic record under an arbitrary full-support prior. No
independence is needed for the choice of level given the chain. -/
theorem coding (p : A → ℝ) (w : A → W) (t : A → ℝ) (z : W → A → ℝ)
    (prob : ∑ a, p a = 1) (pos : ∀ a, 0 < p a)
    (zn : ∀ r a, 0 ≤ z r a) (dom : ∀ a, exp (t a) ≤ z (w a) a)
    (ave : ∀ r, (∑ a, p a * z r a) ≤ 2) :
    (∑ a, p a * t a) ≤ log 2 - ∑ a, p a * log (classMass p w a) := by
  have each (a : A) : classMass p w a * exp (t a) ≤ ∑ b, p b * z (w b) a := by
    unfold classMass
    rw [sum_mul]
    apply le_trans _ (sum_le_sum_of_subset_of_nonneg (filter_subset (fun b => w b = w a) univ)
      (fun b _ _ => mul_nonneg (pos b).le (zn (w b) a)))
    apply sum_le_sum
    intro b hb
    rw [(mem_filter.mp hb).2]
    exact mul_le_mul_of_nonneg_left (dom a) (pos b).le
  have total : (∑ a, p a * (classMass p w a * exp (t a))) ≤ 2 := by
    calc
      _ ≤ ∑ a, p a * ∑ b, p b * z (w b) a :=
        sum_le_sum fun a _ => mul_le_mul_of_nonneg_left (each a) (pos a).le
      _ = ∑ b, p b * ∑ a, p a * z (w b) a := by
        simp only [mul_sum]
        rw [sum_comm]
        apply sum_congr rfl
        intro b _
        apply sum_congr rfl
        intro a _
        ring
      _ ≤ ∑ b, p b * 2 := sum_le_sum fun b _ =>
        mul_le_mul_of_nonneg_left (ave (w b)) (pos b).le
      _ = _ := by rw [← sum_mul, prob, one_mul]
  have linear (a : A) :
      p a * (t a + log (classMass p w a) - log 2 + 1) ≤
        p a * (classMass p w a * exp (t a)) * (1/2) := by
    have pm : 0 < classMass p w a := (pos a).trans_le (single_le_sum
      (s := univ.filter (fun b => w b = w a)) (fun b _ => (pos b).le)
      (mem_filter.mpr ⟨mem_univ _,rfl⟩))
    have v := add_one_le_exp (t a + log (classMass p w a) - log 2)
    rw [exp_sub, exp_add, exp_log pm, exp_log (by norm_num : (0:ℝ)<2)] at v
    linarith only [mul_le_mul_of_nonneg_left v (pos a).le]
  have bound := sum_le_sum (s := univ) fun a _ => linear a
  simp only [mul_add, mul_sub, mul_one, sum_add_distrib, sum_sub_distrib] at bound
  rw [← sum_mul, ← sum_mul, prob] at bound
  linarith only [bound, total]

theorem adaptive (p : A → ℝ) (w : A → W) (t : A → ℝ)
    (s : W → ℕ → ℝ) (y : W → A → ℕ → ℝ) (levels : W → ℕ)
    (prob : ∑ a, p a = 1) (pos : ∀ a, 0 < p a)
    (base : ∀ r, s r 0 = 1) (mono : ∀ r, Monotone (s r))
    (yb : ∀ r a, y r a 0 = 1) (ym : ∀ r a, Antitone (y r a))
    (yp : ∀ r a i, 0 ≤ y r a i)
    (level : ∀ r i, (∑ a, p a * y r a i) ≤ 1 / (s r i)^2)
    (choice : ∀ a, ∃ i ≤ levels (w a), exp (t a) ≤ s (w a) i * y (w a) a i) :
    (∑ a, p a * t a) ≤ log 2 - ∑ a, p a * log (classMass p w a) := by
  apply coding p w t (fun r => cover (s r) (y r) (levels r)) prob pos
  · intro r a
    have z := dominates (s r) (y r) (levels r) a (base r) (mono r)
      (yb r a) (ym r a) (yp r a) 0 (Nat.zero_le _)
    rw [base, yb] at z
    exact le_trans (by norm_num) z
  · intro a
    obtain ⟨i, hi, h⟩ := choice a
    exact h.trans (dominates _ _ _ _ (base _) (mono _) (yb _ _) (ym _ _) (yp _ _) i hi)
  · intro r
    apply le_trans (coverMean _ _ _ prob (base r) (mono r) (level r) (levels r))
    have h : 0 < s r (levels r) := by
      linarith only [mono r (Nat.zero_le (levels r)), base r]
    exact sub_le_self _ (by positivity)

#print axioms coding
#print axioms adaptive

end
end WeakOrder
