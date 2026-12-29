import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! A finite proof of the small-set estimate of projection.md (2).
At the original positive field let P be the probability on the subspace
and let g i x = 1 - σ_i(x). The new partition function divided by the
old one is the expectation in flip_bound. No independence is assumed. -/
namespace WideLoss
open Finset Real

theorem exp_linear {x : ℝ} (hx : 0 ≤ x) (h : x ≤ 1/4) :
    exp x ≤ 1 + 2*x := by
  have ha := add_one_le_exp (-x)
  rw [exp_neg] at ha
  have hb := mul_le_mul_of_nonneg_right ha (exp_pos x).le
  rw [inv_mul_cancel₀ (exp_pos x).ne'] at hb
  apply le_of_mul_le_mul_left _ (show 0 < 1-x by linarith)
  nlinarith

variable {X I : Type*} [Fintype X]

theorem flip_bound (S : Finset I) (β : ℝ) (hβ : 0 ≤ β)
    (small : β * S.card ≤ 1/16)
    (P : X → ℝ) (hn : ∀ x, 0 ≤ P x) (mass : ∑ x, P x = 1)
    (g : I → X → ℝ) (hg : ∀ i ∈ S, ∀ x, 0 ≤ g i x ∧ g i x ≤ 2)
    (reliable : ∀ i ∈ S, ∑ x, P x * g i x ≤ 1/4) :
    ∑ x, P x * exp (-2 * (β * S.card) + 2*β * ∑ i ∈ S, g i x)
      ≤ exp (-(β * S.card)) := by
  let u := fun x => 2*β * ∑ i ∈ S, g i x
  have local_bound (x : X) : exp (u x) ≤ 1 + 2*u x := by
    apply exp_linear
    · exact mul_nonneg (by positivity) (sum_nonneg fun i hi => (hg i hi x).1)
    · have hw : (∑ i ∈ S, g i x) ≤ ∑ _i ∈ S, (2:ℝ) :=
        sum_le_sum fun i hi => (hg i hi x).2
      simp only [sum_const, nsmul_eq_mul] at hw
      unfold u
      nlinarith [mul_le_mul_of_nonneg_left hw hβ]
  have mean : (∑ x, P x * u x) ≤ β * S.card / 2 := by
    calc
      _ = 2*β * ∑ i ∈ S, ∑ x, P x * g i x := by
        rw [sum_comm]
        simp_rw [u, mul_sum]
        refine sum_congr rfl fun x _ => sum_congr rfl fun i _ => ?_
        ring
      _ ≤ 2*β * ∑ _i ∈ S, (1/4:ℝ) :=
        mul_le_mul_of_nonneg_left (sum_le_sum reliable) (by positivity)
      _ = _ := by rw [sum_const, nsmul_eq_mul]; ring
  have h : (∑ x, P x * exp (u x)) ≤ exp (β * S.card) := by
    calc
      _ ≤ ∑ x, P x * (1 + 2*u x) :=
        sum_le_sum fun x _ => mul_le_mul_of_nonneg_left (local_bound x) (hn x)
      _ = 1 + 2 * ∑ x, P x * u x := by
        simp_rw [mul_add, mul_one, sum_add_distrib, mass, mul_sum]
        congr 1
        refine sum_congr rfl fun x _ => ?_
        ring
      _ ≤ _ := by linarith [add_one_le_exp (β * S.card)]
  calc
    _ = exp (-2 * (β * S.card)) * ∑ x, P x * exp (u x) := by
      rw [mul_sum]
      refine sum_congr rfl fun x _ => ?_
      rw [exp_add]
      unfold u
      ring
    _ ≤ exp (-2 * (β * S.card)) * exp (β * S.card) :=
      mul_le_mul_of_nonneg_left h (exp_pos _).le
    _ = _ := by rw [← exp_add]; congr 1; ring

/-- R on the dual space is the mean of a sign. This is the required
triangle inequality, weighted by any probability, including the dual law. -/
theorem sign_triangle (P f g : X → ℝ) (hn : ∀ x, 0 ≤ P x) (mass : ∑ x, P x = 1)
    (hf : ∀ x, f x ≤ 1) (hg : ∀ x, g x ≤ 1) :
    1 - ∑ x, P x * (f x * g x) ≤
      (1 - ∑ x, P x * f x) + (1 - ∑ x, P x * g x) := by
  have h (x : X) :
      P x - P x * (f x * g x) ≤ P x - P x * f x + (P x - P x * g x) := by
    nlinarith [mul_nonneg (hn x) (mul_nonneg (sub_nonneg.mpr (hf x)) (sub_nonneg.mpr (hg x)))]
  simpa only [sum_add_distrib, sum_sub_distrib, mass] using
    sum_le_sum (s := univ) (fun x _ => h x)

#print axioms exp_linear
#print axioms flip_bound
#print axioms sign_triangle
end WideLoss
