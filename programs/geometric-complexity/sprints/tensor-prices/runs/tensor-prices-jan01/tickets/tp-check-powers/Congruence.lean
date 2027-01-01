import Mathlib.Data.Real.Sqrt
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- An independent symmetric step for shifted Gram tables: a single map for
   both sides, for an arbitrary positive gap. -/
namespace ShiftCongruence
open Finset

theorem parameters {c h q : ℝ} (hc : 2 ≤ c) (hh : 0 < h) (hq : 0 ≤ q) :
    ∃ a B D : ℝ, 0 < a ∧ 0 ≤ D ∧ D ≤ B ∧ 2*B ≤ a ∧
      c*(1+a)^2 + q*a^2 = c+h ∧
      a*(1-D*q) = c*B*(1+a) ∧ c*B^2 = D*(2-D*q) := by
  have cp : 0 < c := by linarith
  let z := Real.sqrt (c^2+(c+q)*h)
  have zsq : z^2 = c^2+(c+q)*h := Real.sq_sqrt (by positivity)
  have zn : 0 ≤ z := Real.sqrt_nonneg _
  have zc : c < z := by nlinarith [mul_pos (show 0 < c+q by positivity) hh]
  let a := (z-c)/(c+q)
  have ap : 0 < a := div_pos (by linarith) (by positivity)
  have aeq : c*(1+a)^2 + q*a^2 = c+h := by
    dsimp [a]
    field_simp
    linear_combination (c+q)*zsq
  let R := Real.sqrt ((c+h)/c)
  have rsq : R^2 = (c+h)/c := Real.sq_sqrt (by positivity)
  have rn : 0 ≤ R := Real.sqrt_nonneg _
  have rc : c*R^2 = c+h := by rw [rsq, mul_div_cancel₀ _ cp.ne']
  have ro : 1 ≤ R := by
    have : 1 ≤ (c+h)/c := (le_div_iff₀ cp).mpr (by linarith)
    nlinarith
  have rp : 0 < R := by linarith
  let B := a / (c*R)
  let D := B*a / (R+1+a)
  have bp : 0 < B := by unfold B; positivity
  have dp : 0 < D := by unfold D; positivity
  have bEq : c*R*B = a := mul_div_cancel₀ _ (by positivity)
  have dEq : (R+1+a)*D = B*a := mul_div_cancel₀ _ (by positivity)
  have rot : R*(1-D*q) = 1+a := by
    apply mul_left_cancel₀ (show c*(R+1+a) ≠ 0 by positivity)
    linear_combination rc - aeq - c*R*q*dEq - q*a*bEq
  refine ⟨a, B, D, ap, dp.le, ?_, ?_, aeq, ?_, ?_⟩
  · nlinarith [mul_pos bp rp, mul_nonneg (sub_nonneg.mpr ro) dp.le]
  · nlinarith [mul_le_mul_of_nonneg_right (show 2 ≤ c*R by nlinarith) bp.le]
  · linear_combination c*B*rot - (1-D*q)*bEq
  · apply mul_left_cancel₀ rp.ne'
    linear_combination B*bEq - dEq - D*rot

variable {W : Type*} [Fintype W]

/-- Given laws with moments v and 2v, witnessed by their pairings with
    each word and with v itself, obtain a common nonnegative map. -/
theorem symmetricStep (K : W → W → ℝ) (s p r : W → ℝ) (c h q : ℝ)
    (hc : 2 ≤ c) (hh : 0 < h) (hq : 0 ≤ q)
    (symm : ∀ x y, K x y = K y x)
    (hs : ∀ x, 0 ≤ s x ∧ s x ≤ 1)
    (hp : ∀ x, 0 ≤ p x) (hr : ∀ x, 0 ≤ r x)
    (p1 : ∑ i, p i = 1) (r1 : ∑ i, r i = 1)
    (pk : ∀ y, ∑ i, p i * K i y = s y)
    (rk : ∀ y, ∑ i, r i * K i y = 2*s y)
    (ps : ∑ i, p i * s i = q) (rs : ∑ i, r i * s i = 2*q) :
    ∃ U : W → W → ℝ, (∀ x i, 0 ≤ U x i) ∧
      ∀ x y, (∑ j, U y j * ∑ i, U x i * (c + K i j)) = c+h+K x y := by
  classical
  obtain ⟨a,B,D,_,hd,hdb,hba,constEq,linEq,quadEq⟩ := parameters hc hh hq
  let m x := a-B*s x
  let l x := a-D*s x
  let U (x i : W) := (if i = x then (1 : ℝ) else 0) +
    (2*m x - l x)*p i + (l x - m x)*r i
  have nn (x i : W) : 0 ≤ U x i := by
    obtain ⟨lo,hi⟩ := hs x
    have a1 : 0 ≤ 2*m x - l x := by
      unfold m l
      nlinarith [mul_nonneg hd lo, mul_le_of_le_one_right (hd.trans hdb) hi]
    have a2 : 0 ≤ l x - m x := by
      unfold m l
      linarith [mul_le_mul_of_nonneg_right hdb lo]
    exact add_nonneg (add_nonneg (by split <;> simp) (mul_nonneg a1 (hp i))) (mul_nonneg a2 (hr i))
  have mix (x : W) (f : W → ℝ) :
      ∑ i, U x i * f i = f x + (2*m x-l x)*(∑ i, p i * f i) +
        (l x-m x)*(∑ i, r i * f i) := by
    simp [U, add_mul, sum_add_distrib, ite_mul, mul_assoc, mul_sum]
  have mass (x : W) : ∑ i, U x i = 1 + m x := by
    have z := mix x (fun _ => 1)
    simp only [mul_one, p1, r1] at z
    linarith
  have moment (x y : W) : ∑ i, U x i * K i y = K x y + l x*s y := by
    rw [mix x (fun i => K i y), pk, rk]
    ring
  have proj (x : W) : ∑ i, U x i * s i = s x + l x*q := by
    rw [mix x s, ps, rs]
    ring
  have inner (x j : W) :
      ∑ i, U x i * (c + K i j) = (1 + m x)*c + K j x + l x*s j := by
    simp only [mul_add, sum_add_distrib, ← sum_mul, mass, moment]
    rw [symm x j, add_assoc]
  refine ⟨U, nn, ?_⟩
  intro x y
  simp_rw [inner]
  simp only [mul_add, sum_add_distrib, ← sum_mul, mass, moment]
  simp_rw [mul_left_comm (U y _) (l x), ← mul_sum, proj]
  rw [symm y x]
  unfold m l
  linear_combination constEq + (s x + s y)*linEq + (s x*s y)*quadEq

#print axioms parameters
#print axioms symmetricStep
end ShiftCongruence
