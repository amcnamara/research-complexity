import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Finite section inequalities for i20-check. The target p is a joint
mass. Only the reference u is normalized separately on each section.
Each proposal component q already includes its mixture weight. -/
noncomputable section
namespace TripleSections
open Finset

variable {X Z J : Type} [Fintype X] [Fintype Z] [Fintype J]

section Oscillation
variable {I B : Type} [Fintype I] [DecidableEq I]
open Function

def change (F : (I → B) → ℝ) (i : I) (a b : B) (x : I → B) :=
  F (update x i a) - F (update x i b)

theorem oscillation (F : (I → B) → ℝ) (c : I → ℝ)
    (step : ∀ i a b x, change F i a b x ≤ c i) (x y : I → B) :
    F x - F y ≤ ∑ i, c i := by
  have aux (s : Finset I) (z : I → B) (h : ∀ j ∉ s, z j = y j) :
      F z - F y ≤ ∑ j ∈ s, c j := by
    induction s using Finset.induction_on generalizing z with
    | empty =>
      have hz : z = y := funext fun j => h j (by simp)
      simp [hz]
    | @insert i s hi ih =>
      have hr : ∀ j ∉ s, update z i (y i) j = y j := by
        intro j hj
        by_cases hji : j = i
        · subst j; simp
        · rw [update_of_ne hji]
          exact h j (by simp [hji, hj])
      have hs := step i (z i) (y i) z
      simp only [change, update_eq_self] at hs
      rw [sum_insert hi]
      linarith [ih _ hr]
  exact aux univ x (by simp)

-- The diagonal mixed difference vanishes, so one may set w i i = 0.
-- G has the increments of the product of baseline conditionals.
theorem mixed (F G : (I → B) → ℝ) (base : I → B) (w : I → I → ℝ)
    (ref : ∀ i a b x, change G i a b x = change F i a b base)
    (rect : ∀ i j a b d e x, change (change F i a b) j d e x ≤ w i j)
    (x y : I → B) :
    (F x - G x) - (F y - G y) ≤ ∑ i, ∑ j, w i j := by
  apply oscillation (fun z => F z - G z) (fun i => ∑ j, w i j) _ x y
  intro i a b z
  have h := oscillation (change F i a b) (w i) (fun j => rect i j a b) z base
  rw [← ref i a b z] at h
  simp only [change] at h ⊢
  linarith

theorem crossBound (p u : (I → B) → ℝ) (base : I → B) (w : I → I → ℝ)
    (hp : ∀ x, 0 < p x) (hu : ∀ x, 0 < u x)
    (ref : ∀ i a b x, change (Real.log ∘ u) i a b x =
      change (Real.log ∘ p) i a b base)
    (rect : ∀ i j a b d e x,
      change (change (Real.log ∘ p) i a b) j d e x ≤ w i j)
    (x y : I → B) :
    p x * u y ≤ Real.exp (∑ i, ∑ j, w i j) * u x * p y := by
  have h := mixed _ _ base w ref rect x y
  simp only [comp_apply] at h
  have hl : Real.log (p x) + Real.log (u y) ≤
      (∑ i, ∑ j, w i j) + Real.log (u x) + Real.log (p y) := by linarith
  have he := Real.exp_le_exp.mpr hl
  simpa only [Real.exp_add, Real.exp_log (hp x), Real.exp_log (hu y),
    Real.exp_log (hu x), Real.exp_log (hp y)] using he

#print axioms TripleSections.mixed
#print axioms TripleSections.crossBound
end Oscillation

theorem sectionBound (p u : X → ℝ) (bad : Finset X) (M a : ℝ)
    (hp : ∀ x, 0 ≤ p x) (hu : ∑ x, u x = 1) (hm : 0 ≤ M)
    (cross : ∀ x y, p x * u y ≤ M * u x * p y)
    (small : ∑ x ∈ bad, u x ≤ a) :
    ∑ x ∈ bad, p x ≤ M * a * ∑ x, p x := by
  have atom (x : X) : p x ≤ M * u x * ∑ y, p y := by
    have h := sum_le_sum (s := univ) (fun y _ => cross x y)
    rwa [← mul_sum, ← mul_sum, hu, mul_one] at h
  calc
    _ ≤ ∑ x ∈ bad, M * u x * ∑ y, p y := sum_le_sum fun x _ => atom x
    _ = M * (∑ x ∈ bad, u x) * ∑ y, p y := by rw [← sum_mul, ← mul_sum]
    _ ≤ _ := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left small hm)
      (sum_nonneg fun x _ => hp x)

theorem transfer [DecidableEq X] (p u : Z → X → ℝ) (q : J → Z → X → ℝ)
    (A : Z → Finset X) (M a b : ℝ)
    (hp : ∀ z x, 0 ≤ p z x) (pt : ∑ z, ∑ x, p z x = 1)
    (hu : ∀ z, ∑ x, u z x = 1) (hm : 0 ≤ M)
    (cross : ∀ z x y, p z x * u z y ≤ M * u z x * p z y)
    (small : ∀ z, ∑ x ∈ (A z)ᶜ, u z x ≤ a)
    (hq : ∀ j z x, 0 ≤ q j z x) (qt : ∑ j, ∑ z, ∑ x, q j z x = 1)
    (cap : ∀ j z, 0 < ∑ x, q j z x →
      (∑ x ∈ A z, q j z x) / (∑ x, q j z x) ≤ b) :
    (∑ z, ∑ x ∈ (A z)ᶜ, p z x) ≤ M * a ∧
    (∑ j, ∑ z, ∑ x ∈ A z, q j z x) ≤ b := by
  constructor
  · have h := sum_le_sum (s := univ) fun z _ =>
      sectionBound (p z) (u z) (A z)ᶜ M a (hp z) (hu z) hm (cross z) (small z)
    rwa [← mul_sum, pt, mul_one] at h
  · have per (j : J) (z : Z) :
        ∑ x ∈ A z, q j z x ≤ b * ∑ x, q j z x := by
      rcases (sum_nonneg (s := univ) (fun x _ => hq j z x)).eq_or_lt with zero | pos
      · have sub := sum_le_sum_of_subset_of_nonneg (subset_univ (A z))
          (fun x _ _ => hq j z x)
        rw [← zero, mul_zero]
        exact sub.trans zero.ge
      · exact (div_le_iff₀ pos).mp (cap j z pos)
    have h := sum_le_sum (s := univ) fun j _ =>
      sum_le_sum (s := univ) fun z _ => per j z
    simp only [← mul_sum, qt, mul_one] at h
    exact h

#print axioms TripleSections.sectionBound
#print axioms TripleSections.transfer
end TripleSections
