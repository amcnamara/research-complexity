import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
open Finset Real

namespace CornerCheck

/-- The local winner and flipped word have equal hit probability.
    The term for a label with a winner hit always vanishes.
    Put z = 1 for survival alone, or z ≥ 2 to price repeated hits. -/
theorem hits {J W : Type} [Fintype J] [DecidableEq J] [Fintype W]
    (p hit flip : J → W → ℝ) (u : J → ℝ) (z : ℝ) (hz : 1 ≤ z)
    (mass : ∀ j, ∑ w, p j w = 1) (prob : ∀ j w, 0 ≤ p j w)
    (old : ∀ j, ∑ w, p j w * hit j w = u j)
    (new : ∀ j, ∑ w, p j w * flip j w = u j)
    (hp : ∀ j w, 0 ≤ hit j w) (hq : ∀ j w, hit j w ≤ 1)
    (fp : ∀ j w, 0 ≤ flip j w) :
    (∑ x : J → W, ∏ j, p j (x j) * ((1-hit j (x j)) * (1+(z-1)*flip j (x j)))) ≤
      exp ((z-2) * ∑ j, u j) := by
  let f (j : J) (w : W) := p j w * ((1-hit j w) * (1+(z-1)*flip j w))
  change (∑ x : J → W, ∏ j, f j (x j)) ≤ _
  rw [← Fintype.prod_sum f, Finset.mul_sum, Real.exp_sum]
  apply Finset.prod_le_prod
  · exact fun j _ => sum_nonneg fun w _ => mul_nonneg (prob j w)
      (mul_nonneg (sub_nonneg.mpr (hq j w))
        (add_nonneg zero_le_one (mul_nonneg (sub_nonneg.mpr hz) (fp j w))))
  intro j _
  calc
    _ ≤ ∑ w, (p j w - p j w * hit j w + (z-1) * (p j w * flip j w)) := by
      apply sum_le_sum
      intro w _
      unfold f
      linarith [mul_nonneg (mul_nonneg (prob j w) (hp j w))
        (mul_nonneg (sub_nonneg.mpr hz) (fp j w))]
    _ = (z-2) * u j + 1 := by
      rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, mass, old, new]
      ring
    _ ≤ _ := Real.add_one_le_exp _

theorem meanExp {X : Type} [Fintype X] (p y : X → ℝ) (M : ℝ)
    (pos : ∀ x, 0 ≤ p x) (mass : ∑ x, p x = 1) (hM : 0 < M)
    (small : ∑ x, p x * exp (y x) ≤ M) :
    ∑ x, p x * y x ≤ log M := by
  have e : ∑ x, p x * (y x - log M + 1) ≤ 1 := by
    calc
      _ ≤ ∑ x, p x * exp (y x - log M) :=
        sum_le_sum fun x _ => mul_le_mul_of_nonneg_left (Real.add_one_le_exp _) (pos x)
      _ ≤ 1 := by
        simp_rw [Real.exp_sub, Real.exp_log hM, div_eq_mul_inv, ← mul_assoc]
        rw [← sum_mul, ← div_eq_mul_inv, div_le_iff₀ hM, one_mul]
        exact small
  simp only [mul_add, mul_sub, mul_one, sum_add_distrib, sum_sub_distrib,
    ← sum_mul, mass, one_mul] at e
  linarith

/-- The position selected may depend on every prescription. Use the
    score a i x = (log z) * K i x and the correction t = z - 2.
    This also works at t = 0 where each fixed exponential costs at most one. -/
theorem reuse {I X : Type} [Fintype I] [Fintype X]
    (p live : X → ℝ) (a : I → X → ℝ) (pick : X → I)
    (s t : ℝ) (hs : 0 ≤ s) (ht : 0 ≤ t)
    (mass : ∑ x, p x = 1) (prob : ∀ x, 0 ≤ p x)
    (flag : ∀ x, live x = 0 ∨ live x = 1)
    (survive : ∑ x, p x * live x ≤ exp (-s))
    (single : ∀ i, ∑ x, p x * live x * exp (a i x) ≤ exp (t*s)) :
    ∑ x, p x * live x * a (pick x) x ≤ log (1 + Fintype.card I) + t := by
  let y := fun x => live x * (a (pick x) x - t*s)
  have b (x : X) : p x * exp (y x) ≤
      p x + ∑ i, p x * live x * exp (a i x - t*s) := by
    rcases flag x with h | h
    · simp [y, h]
    · have h₁ := Finset.single_le_sum (f := fun i => p x * live x * exp (a i x - t*s))
        (fun _ _ => mul_nonneg (mul_nonneg (prob x) (by rw [h]; norm_num)) (exp_nonneg _))
        (mem_univ (pick x))
      simp only [h, mul_one] at h₁
      simp only [y, h, one_mul, mul_one]
      exact h₁.trans (le_add_of_nonneg_left (prob x))
  have h : ∑ x, p x * exp (y x) ≤ 1 + Fintype.card I := by
    refine (sum_le_sum (fun x _ => b x)).trans ?_
    rw [sum_add_distrib, mass, sum_comm]
    apply add_le_add le_rfl
    calc
      _ ≤ ∑ _ : I, (1:ℝ) := by
        apply sum_le_sum
        intro i _
        simp_rw [Real.exp_sub, div_eq_mul_inv, ← mul_assoc]
        rw [← sum_mul, ← div_eq_mul_inv, div_le_iff₀ (exp_pos _), one_mul]
        exact single i
      _ = _ := by simp
  have val := meanExp p y _ prob mass (by positivity) h
  have ss : (∑ x, p x * live x) * s ≤ 1 := by
    refine (mul_le_mul_of_nonneg_right survive hs).trans ?_
    rw [Real.exp_neg, mul_comm, ← div_eq_mul_inv, div_le_iff₀ (exp_pos _), one_mul]
    linarith [Real.add_one_le_exp s]
  simp only [y, ← mul_assoc, mul_sub, sum_sub_distrib, ← sum_mul] at val
  linarith [mul_le_mul_of_nonneg_right ss ht]

#print axioms hits
#print axioms reuse
end CornerCheck
