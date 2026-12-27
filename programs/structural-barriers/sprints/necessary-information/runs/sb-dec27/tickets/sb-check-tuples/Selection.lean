import Mathlib.Analysis.SpecialFunctions.Trigonometric.Series
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Selection after seeing all marks. At a fixed array, a mark (including
its sampled slot labels) is uniform on a finite space. The header can be
any function of the entire vector of these independent marks. -/

noncomputable section
namespace TupleSelection
open Finset Real
open scoped BigOperators Classical

variable {T I M : Type} [Fintype T] [DecidableEq T]
    [Fintype I] [Nonempty I] [Fintype M] [Nonempty M]

/-- A menu of additive scores, with a unit exponential budget per coordinate.
The rule selecting a menu entry need not be independent of the sample. -/
theorem chosen (A : (T → I) → M) (f : M → T → I → ℝ)
    (budget : ∀ m t, (𝔼 i, exp (f m t i)) ≤ 1) :
    (𝔼 x, ∑ t, f (A x) t (x t)) ≤ log (Fintype.card M) := by
  let g (m : M) (x : T → I) := ∑ t, f m t (x t)
  have fixed (m : M) : (𝔼 x, exp (g m x)) ≤ 1 := by
    have split : (𝔼 x : T → I, exp (g m x)) = ∏ t, 𝔼 i, exp (f m t i) := by
      simp_rw [Fintype.expect_eq_sum_div_card, g, exp_sum]
      rw [prod_div_distrib, Fintype.prod_sum (κ := fun _ : T => I)
          (fun t i => exp (f m t i)), prod_const, card_univ, Fintype.card_fun, Nat.cast_pow]
    rw [split]
    exact prod_le_one (fun _ _ => expect_nonneg fun _ _ => (exp_pos _).le)
      fun t _ => budget m t
  let n : ℝ := Fintype.card M
  have pos : 0 < n := by unfold n; exact_mod_cast Fintype.card_pos
  have test (x : T → I) : n * (g (A x) x - log n + 1) ≤ ∑ m, exp (g m x) := by
    refine le_trans ?_ (single_le_sum (f := fun m => exp (g m x))
      (fun _ _ => (exp_pos _).le) (mem_univ (A x)))
    have h := add_one_le_exp (g (A x) x - log n)
    rwa [exp_sub, exp_log pos, le_div_iff₀ pos, mul_comm] at h
  have avg := expect_le_expect (s := univ) fun x _ => test x
  rw [← mul_expect, expect_add_distrib, expect_sub_distrib, Fintype.expect_const,
    Fintype.expect_const] at avg
  conv_rhs at avg => rw [expect_sum_comm]
  have cap := sum_le_sum (s := univ) fun m _ => fixed m
  rw [sum_const, card_univ, nsmul_eq_mul, mul_one] at cap
  have q := le_of_mul_le_mul_left ((avg.trans cap).trans (mul_one n).ge) pos
  change (𝔼 x, g (A x) x) ≤ log n
  linarith only [q]

/-- A fresh-row probability bound for every fixed header controls the
expected score on the rows used to select the header. -/
theorem empirical (A : (T → I) → M) (win : M → I → Bool)
    {ρ : ℝ} (bound : ∀ m, (𝔼 i, if win m i then (1:ℝ) else 0) ≤ ρ) (L : ℝ) :
    L * (𝔼 x, ∑ t, if win (A x) (x t) then (1:ℝ) else 0) ≤
      log (Fintype.card M) + Fintype.card T * (exp L * ρ) := by
  let hit (m : M) (i : I) : ℝ := if win m i then 1 else 0
  let c := exp L * ρ
  let f (m : M) (_ : T) (i : I) := L * hit m i - c
  have valid (m : M) (t : T) : (𝔼 i, exp (f m t i)) ≤ 1 := by
    have p (i : I) : exp (f m t i) ≤ (1 + exp L * hit m i) / exp c := by
      unfold f hit
      rw [exp_sub]
      apply div_le_div_of_nonneg_right _ (exp_pos c).le
      split <;> simp
    refine le_trans (expect_le_expect fun i _ => p i) ?_
    simp_rw [div_eq_mul_inv]
    rw [← expect_mul, expect_add_distrib, ← mul_expect, Fintype.expect_const,
      ← div_eq_mul_inv, div_le_one (exp_pos c)]
    have b : exp L * (𝔼 i, hit m i) ≤ c :=
      mul_le_mul_of_nonneg_left (bound m) (exp_pos L).le
    linarith only [b, add_one_le_exp c]
  have h := chosen A f valid
  simp_rw [f, sum_sub_distrib, ← mul_sum, sum_const, card_univ, nsmul_eq_mul,
    expect_sub_distrib, ← mul_expect, Fintype.expect_const] at h
  exact sub_le_iff_le_add.mp h

def sign (v d : Bool) : ℝ := if v = d then 1 else -1

private theorem fair (d : Bool) :
    (𝔼 b : Bool, exp (sign b d / 6 - 1/72)) ≤ 1 := by
  have eq : (𝔼 b : Bool, exp (sign b d / 6 - 1/72)) =
      cosh (1/6) / exp ((1/6)^2/2) := by
    rw [Fintype.expect_eq_sum_div_card, Fintype.sum_bool, cosh_eq]
    cases d <;> simp [sign, exp_sub] <;> ring_nf
  rw [eq, div_le_iff₀ (exp_pos _), one_mul]
  exact cosh_le_exp_half_sq _

/-- For one fixed header, observed tuple and requested column, the table
is uniform. The reader has only the report and the index in this column. -/
theorem charge (B : (T → Bool) → M) (D : M → T → Bool) (P : Finset T) :
    (∑ i ∈ P, ((𝔼 v, sign (v i) (D (B v) i)) / 6 - 1/72)) ≤
      log (Fintype.card M) := by
  let f (m : M) (i : T) (b : Bool) := if i ∈ P then sign b (D m i) / 6 - 1/72 else 0
  have ok (m : M) (i : T) : (𝔼 b, exp (f m i b)) ≤ 1 := by
    by_cases test : i ∈ P
    · simpa only [f, if_pos test] using fair (D m i)
    · simp [f, test]
  have h := chosen B f ok
  have eq (v : T → Bool) :
      (∑ i, f (B v) i (v i)) = ∑ i ∈ P, (sign (v i) (D (B v) i) / 6 - 1/72) := by
    unfold f
    rw [← sum_filter]
    simp
  simp_rw [eq, expect_sum_comm, expect_sub_distrib, Fintype.expect_const,
    div_eq_mul_inv, ← expect_mul] at h
  simpa only [div_eq_mul_inv] using h

theorem list_capacity (B : (T → Bool) → M) (D : M → T → Bool)
    (P : Finset T) (high : ∀ i ∈ P, 1/6 ≤ 𝔼 v, sign (v i) (D (B v) i)) :
    (P.card:ℝ) ≤ 72 * log (Fintype.card M) := by
  have step (i : T) (hi : i ∈ P) :
      (1:ℝ)/72 ≤ (𝔼 v, sign (v i) (D (B v) i))/6 - 1/72 := by
    linarith only [high i hi]
  have h := (sum_le_sum step).trans (charge B D P)
  rw [sum_const, nsmul_eq_mul] at h
  linarith only [h]

/-- First-cut indexing under a fixed seed with high average score. -/
theorem indexing (B : (T → Bool) → M) (D : M → T → Bool)
    (good : (Fintype.card T:ℝ)/3 ≤ ∑ i, 𝔼 v, sign (v i) (D (B v) i)) :
    (Fintype.card T:ℝ) ≤ 24 * log (Fintype.card M) := by
  have h := charge B D univ
  simp_rw [sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul,
    div_eq_mul_inv, ← sum_mul] at h
  linarith only [good,h]

#print axioms chosen
#print axioms empirical
#print axioms charge
#print axioms list_capacity
#print axioms indexing

end TupleSelection
