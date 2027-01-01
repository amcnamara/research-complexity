import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar and finite-certificate parts of the matrix bound.
The localized moment and determinant inequalities are hypotheses. -/
namespace CenterPrice
open Finset

/-- If a violating point is present, the additive-one query cannot stop.
    The exact attained solution has small allowance. -/
theorem query (score v trace penalty b cap eps : ℝ)
    (hpen : 0 < penalty) (hp : penalty * eps = cap + 2)
    (hscore : score = trace - penalty * b) (ht : trace ≤ cap)
    (hv : 0 ≤ v) (h : v ≤ score+1) : -1 ≤ score ∧ b ≤ eps := by
  refine ⟨by linarith, ?_⟩
  apply le_of_mul_le_mul_left _ hpen
  linarith

/-- The two scalar implications used on exit and on the remaining masks. -/
theorem retain (l trace score m α norm c : ℝ)
    (hl : 0 < l) (hs : score ≤ 8*l-1) (ht : trace ≤ score+1)
    (hm : m ≤ 1/2) (hn : norm ≤ 2*l) (ha : 0 ≤ α) (he : 100*l*α=1)
    (hc : c ≤ m+3*α*norm) : trace ≤ 8*l ∧ 8*l*c ≤ 8*l := by
  have hc' : c ≤ 1 := by
    linarith [mul_le_mul_of_nonneg_left hn ha]
  exact ⟨by linarith, by nlinarith⟩

/-- After retaining the constant and linear terms of the determinant ratio
    and applying Bernoulli's inequality, every update more than doubles it. -/
theorem update (l β power trace ratio : ℝ) (hl : 2 ≤ l)
    (hb : 0 ≤ β) (he : 2*l*β=1) (hp : 1/2 ≤ power)
    (ht : 8*l-1 < trace)
    (hr : power * (1-β+β*trace) ≤ ratio) : 2 < ratio := by
  have bnd : β ≤ 1/4 := by nlinarith
  have block : 4 < 1-β+β*trace := by
    linarith [mul_le_mul_of_nonneg_left ht.le hb]
  nlinarith

/-- Here p = L(f²), u = L((J−3/2) f²), v = L((J−3/2)² f²).
    The second hypothesis is positivity of one degree-higher square. -/
theorem countCap (p u v c err base : ℝ)
    (hp : 0 ≤ p) (hs : 0 ≤ c^2*p-2*c*u+v)
    (hc : 1 ≤ c) (hb : base ≤ c^2)
    (he : 0 ≤ err) (hm : v ≤ base*p+2*err) :
    -err ≤ c*p-u := by
  have pos : 0 < c := by linarith
  apply le_of_mul_le_mul_left _ pos
  nlinarith [mul_le_mul_of_nonneg_right hb hp]

variable {I : Type*} [Fintype I]

/-- Sum the cap terms over all roots in the interval identity. -/
theorem capError (cost norm : I → ℝ) (base err budget δ : ℝ)
    (he : 0 ≤ err) (hp : 0 ≤ base)
    (h : ∀ i, -err * norm i ≤ cost i)
    (hn : (∑ i, norm i) ≤ budget)
    (hb : err*budget ≤ δ/64) :
    -δ/64 ≤ base + ∑ i, cost i := by
  have hsum := sum_le_sum (s := (univ : Finset I)) (fun i _ => h i)
  rw [← mul_sum] at hsum
  linarith [mul_le_mul_of_nonneg_left hn he]

/-- The remaining quadratic count is small, irrespective of how many
    earlier matrices were needed. The weights here have total at most one. -/
theorem residual (paid loss quadratic mass δ allowance : ℝ)
    (hd : 0 < δ) (ha : allowance ≤ δ/64)
    (hp : -δ/64 ≤ paid)
    (hv : paid + loss ≤ -δ + allowance)
    (hl : loss = quadratic/2 - mass/8) : quadratic < mass/4 := by
  linarith

/-- bad i is the remaining weight at i after retaining the next center. -/
theorem halve (w bad readout : I → ℝ)
    (h : ∀ i, bad i / 2 ≤ w i * readout i)
    (hsmall : (∑ i, w i * readout i) < (∑ i, w i)/4) :
    (∑ i, bad i) < (∑ i, w i)/2 := by
  have hsum := sum_le_sum (s := (univ : Finset I)) (fun i _ => h i)
  simp only [div_eq_mul_inv, ← sum_mul] at hsum
  linarith

theorem finalQuery (δ paid unpaid mass b : ℝ) (hd : 0 < δ)
    (hp : -δ/64 ≤ paid) (hu : -mass/8 ≤ unpaid)
    (hm : mass ≤ δ/4) (hb : b ≤ δ/64) :
    -δ+b < paid+unpaid := by
  linarith

/-- Conditional ordering identity, using real scalars before the Boolean
    substitution. -/
noncomputable def hit (x : ℝ) : ℝ := (x-1)*(x-2)/2

theorem splitHits (J K φ : ℝ) :
    hit (J+K) = (hit J-φ) + φ*hit K + (φ-1+J)*K + (1-φ)*(K*(K-1)/2) := by
  unfold hit
  ring

#print axioms query
#print axioms retain
#print axioms update
#print axioms countCap
#print axioms capError
#print axioms residual
#print axioms halve
#print axioms finalQuery
#print axioms splitHits
end CenterPrice
