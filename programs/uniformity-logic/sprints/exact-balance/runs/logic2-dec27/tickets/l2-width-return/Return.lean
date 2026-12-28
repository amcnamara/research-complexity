import Mathlib.Analysis.SpecialFunctions.Trigonometric.Chebyshev
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/-! The endpoint separator used after the two conditional mass telescopes. -/
namespace NestedReturn
open Polynomial Polynomial.Chebyshev Finset

/-- The removable quotient (1 - T_r(X))/(1 - X). -/
noncomputable def K : ℕ → ℝ[X]
  | 0 => 0
  | 1 => 1
  | n+2 => C 2 + C 2 * X * K (n+1) - K n

theorem degK (n : ℕ) : (K n).natDegree ≤ n-1 := by
  induction n using Nat.twoStepInduction with
  | zero => simp [K]
  | one => simp [K]
  | more n a b =>
    rw [K]
    refine (natDegree_sub_le _ _).trans (max_le ?_ (a.trans (by omega)))
    refine (natDegree_add_le _ _).trans (max_le (by simp) ?_)
    refine natDegree_mul_le.trans ?_
    have h : (C (2:ℝ) * X).natDegree ≤ 1 :=
      natDegree_mul_le.trans (by simp)
    omega

theorem atOne (n : ℕ) : (K n).eval 1 = (n:ℝ)^2 := by
  induction n using Nat.twoStepInduction with
  | zero => simp [K]
  | one => simp [K]
  | more n a b =>
    rw [K, eval_sub, eval_add, eval_mul, eval_mul, eval_X, eval_C, b, a]
    push_cast
    ring

theorem quotient (n : ℕ) (x : ℝ) :
    (1-x) * (K n).eval x = 1 - (T ℝ (n:ℤ)).eval x := by
  induction n using Nat.twoStepInduction with
  | zero => simp [K]
  | one => simp [K]
  | more n a b =>
    rw [K, eval_sub, eval_add, eval_mul, eval_mul, eval_X, eval_C]
    rw [Nat.cast_add, Nat.cast_ofNat, T_add_two, eval_sub, eval_mul, eval_mul, eval_X]
    rw [Nat.cast_add, Nat.cast_one] at b
    simp only [eval_ofNat]
    linear_combination 2 * x * b - a

noncomputable def z (N i : ℕ) : ℝ := 1 - 2*(i:ℝ)/N

theorem small (r N i : ℕ) (hi : 0 < i) (hiN : i ≤ N) :
    ((K r).eval (z N i))^2 ≤ ((N:ℝ)/i)^2 := by
  have i' : (0:ℝ) < i := by exact_mod_cast hi
  have le : (i:ℝ) ≤ N := by exact_mod_cast hiN
  have N' : (0:ℝ) < N := lt_of_lt_of_le i' le
  have pos : (0:ℝ) < 2*i/N := by positivity
  have h : -1 ≤ z N i := by
    have : (2:ℝ)*i/N ≤ 2 := (div_le_iff₀ N').mpr (by linarith)
    unfold z
    linarith
  have h' : z N i ≤ 1 := sub_le_self _ pos.le
  have c := T_real_cos (Real.arccos (z N i)) (r:ℤ)
  rw [Real.cos_arccos h h'] at c
  have e := quotient r (z N i)
  rw [c, show 1-z N i = 2*(i:ℝ)/N by unfold z; ring] at e
  have lo : 0 ≤ (K r).eval (z N i) := by
    apply nonneg_of_mul_nonneg_right _ pos
    rw [e]
    exact sub_nonneg.mpr (Real.cos_le_one _)
  have up : (K r).eval (z N i) ≤ (N:ℝ)/i := by
    apply le_of_mul_le_mul_left _ pos
    rw [e, show 2*(i:ℝ)/N * ((N:ℝ)/i) = 2 by field_simp]
    linarith [Real.neg_one_le_cos (((r:ℤ):ℝ) * Real.arccos (z N i))]
  exact pow_le_pow_left₀ lo up 2

/-- After the leading disagreement, all later signed coefficients may be
arbitrary numbers in [-1,1]. Only the lower bound is needed here. -/
theorem separate (N r : ℕ) (big : 4 * N ≤ r^2) (hp : 0 < N)
    (d : ℕ → ℝ) (first : d 0 = 1) (bounded : ∀ i, i ≤ N → -1 ≤ d i) :
    ¬ (∀ P : ℝ[X], P.natDegree ≤ 2*(r-1) →
         ∑ i ∈ range (N+1), d i * P.eval (z N i) = 0) := by
  intro vanish
  have h := vanish (K r ^ 2) (by rw [natDegree_pow]; exact Nat.mul_le_mul_left _ (degK r))
  rw [sum_range_succ', first, show z N 0 = 1 by simp [z], eval_pow, atOne, one_mul] at h
  let f := fun i : ℕ => 2 * (N:ℝ)^2 / ((i:ℝ)+1)
  have tail : ∑ i ∈ range N, (f (i+1) - f i) ≤
      ∑ i ∈ range N, d (i+1) * (K r ^ 2).eval (z N (i+1)) := by
    apply sum_le_sum
    intro i hi
    have lt := mem_range.mp hi
    have hiN : i+1 ≤ N := lt
    rw [eval_pow]
    calc
      _ ≤ -((N:ℝ)/(↑(i+1:ℕ):ℝ))^2 := by
        dsimp only [f]
        push_cast
        have hn : (0:ℝ) ≤ i := by positivity
        rw [div_sub_div _ _ (by positivity) (by positivity), div_pow, ← neg_div]
        apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
        nlinarith only [mul_nonneg (sq_nonneg (N:ℝ)) (mul_nonneg hn (show (0:ℝ) ≤ i+1 by positivity))]
      _ ≤ -((K r).eval (z N (i+1)))^2 :=
        neg_le_neg (small r N (i+1) (Nat.succ_pos _) hiN)
      _ ≤ _ := by
        simpa using mul_le_mul_of_nonneg_right (bounded (i+1) hiN)
          (sq_nonneg ((K r).eval (z N (i+1))))
  rw [sum_range_sub] at tail
  have f0 : f 0 = 2 * (N:ℝ)^2 := by simp [f]
  have fn : 0 ≤ f N := by dsimp [f]; positivity
  have b : (4:ℝ) * N ≤ (r:ℝ)^2 := by exact_mod_cast big
  have n : (0:ℝ) < N := by exact_mod_cast hp
  have bb := pow_le_pow_left₀ (by positivity) b 2
  nlinarith [sq_pos_of_pos n]

#print axioms degK
#print axioms atOne
#print axioms quotient
#print axioms small
#print axioms separate

end NestedReturn
