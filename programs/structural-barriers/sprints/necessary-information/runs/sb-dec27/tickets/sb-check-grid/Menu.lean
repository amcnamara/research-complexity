import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Charge a finite menu once, even if the chosen entry depends on all
outcomes. Each fixed entry has a set of normalized site scores.
Only their exponential moment must factor within that entry.
-/
namespace GridReview

open Real
variable {Ω I J : Type*} [Fintype Ω] [Fintype J]

theorem boundedExp (x : ℝ) (lo : 0 ≤ x) (hi : x ≤ 1) :
    exp (-x) ≤ 1 - x / 2 := by
  rw [exp_neg, inv_le_iff_one_le_mul₀ (exp_pos x)]
  have aux := mul_le_mul_of_nonneg_left (Real.add_one_le_exp x)
    (show 0 ≤ 1 - x / 2 by linarith)
  nlinarith only [aux, mul_nonneg lo (sub_nonneg.mpr hi)]

theorem oneList (w : Ω → ℝ) (hw : ∀ o, 0 ≤ w o) (mass : ∑ o, w o = 1)
    (s : Finset I) (x : I → Ω → ℝ) (p : ℝ)
    (bound : ∀ i ∈ s, ∀ o, 0 ≤ x i o ∧ x i o ≤ 1)
    (mean : ∀ i ∈ s, ∑ o, w o * x i o = p)
    (factor : ∑ o, w o * exp (-(∑ i ∈ s, x i o)) =
      ∏ i ∈ s, ∑ o, w o * exp (-x i o)) :
    ∑ o, w o * exp (-(∑ i ∈ s, x i o)) ≤ exp (-(s.card : ℝ) * p / 2) := by
  rw [factor]
  calc
    _ ≤ ∏ _i ∈ s, exp (-p / 2) := by
      apply Finset.prod_le_prod
      · intro i _
        exact Finset.sum_nonneg fun o _ => mul_nonneg (hw o) (exp_pos _).le
      intro i hi
      calc
        _ ≤ ∑ o, (w o - w o * x i o * (1/2)) := by
          apply Finset.sum_le_sum
          intro o _
          have b := boundedExp _ (bound i hi o).1 (bound i hi o).2
          linarith only [mul_le_mul_of_nonneg_left b (hw o)]
        _ ≤ exp (-p / 2) := by
          rw [Finset.sum_sub_distrib, ← Finset.sum_mul, mass, mean i hi]
          linarith only [Real.add_one_le_exp (-p / 2)]
    _ = _ := by
      rw [Finset.prod_const, ← Real.exp_nat_mul]
      congr 1
      ring

theorem selected (w : Ω → ℝ) (hw : ∀ o, 0 ≤ w o) (mass : ∑ o, w o = 1)
    (z : J → Ω → ℝ) (choose : Ω → J) (budget cost : ℝ)
    (size : (Fintype.card J : ℝ) ≤ exp budget)
    (h : ∀ j, ∑ o, w o * exp (-z j o) ≤ exp (-cost)) :
    cost - budget ≤ ∑ o, w o * z (choose o) o := by
  let t := ∑ o, w o * z (choose o) o
  have lower : 1 ≤ exp t * (∑ o, w o * exp (-z (choose o) o)) := by
    calc
      (1 : ℝ) = ∑ o, ((w o * t - w o * z (choose o) o) + w o) := by
        rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.sum_mul, mass]
        change 1 = 1 * t - t + 1
        ring
      _ ≤ _ := by
        rw [Finset.mul_sum]
        apply Finset.sum_le_sum
        intro o _
        have b := Real.add_one_le_exp (t + -z (choose o) o)
        rw [exp_add] at b
        linarith only [mul_le_mul_of_nonneg_left b (hw o)]
  have upper : (∑ o, w o * exp (-z (choose o) o)) ≤ exp budget * exp (-cost) := by
    calc
      _ ≤ ∑ o, ∑ j, w o * exp (-z j o) := by
        apply Finset.sum_le_sum
        intro o _
        exact Finset.single_le_sum
          (f := fun j => w o * exp (-z j o))
          (fun _ _ => mul_nonneg (hw o) (exp_pos _).le) (Finset.mem_univ (choose o))
      _ ≤ ∑ _j : J, exp (-cost) := by
        rw [Finset.sum_comm]
        exact Finset.sum_le_sum (fun j _ => h j)
      _ ≤ _ := by
        rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
        exact mul_le_mul_of_nonneg_right size (exp_pos _).le
  have e := lower.trans (mul_le_mul_of_nonneg_left upper (exp_pos t).le)
  rw [← exp_add, ← exp_add, Real.one_le_exp_iff] at e
  change cost - budget ≤ t
  linarith only [e]

/-- Each list may pick its own sites. A common lower bound on half
    the expected normalized count loses at most the log menu size. -/
theorem menu (w : Ω → ℝ) (hw : ∀ o, 0 ≤ w o) (mass : ∑ o, w o = 1)
    (s : J → Finset I) (x : I → Ω → ℝ) (p : ℝ) (choose : Ω → J)
    (bound : ∀ i o, 0 ≤ x i o ∧ x i o ≤ 1)
    (mean : ∀ i, ∑ o, w o * x i o = p)
    (factor : ∀ j, ∑ o, w o * exp (-(∑ i ∈ s j, x i o)) =
      ∏ i ∈ s j, ∑ o, w o * exp (-x i o))
    (budget cost : ℝ) (size : (Fintype.card J : ℝ) ≤ exp budget)
    (large : ∀ j, cost ≤ ((s j).card : ℝ) * p / 2) :
    cost - budget ≤ ∑ o, w o * (∑ i ∈ s (choose o), x i o) := by
  apply selected w hw mass (fun j o => ∑ i ∈ s j, x i o) choose budget cost size
  intro j
  have h := oneList w hw mass (s j) x p (fun i _ => bound i)
    (fun i _ => mean i) (factor j)
  exact h.trans (Real.exp_le_exp.mpr (by linarith only [large j]))

#print axioms menu

#print axioms boundedExp
#print axioms oneList
#print axioms selected
end GridReview
