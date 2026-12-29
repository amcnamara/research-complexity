import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LocalPatterns
open Finset

/-- Squared norm on the untouched group, in coordinates for the
constant, the parity contrast, and the remaining centered directions. -/
theorem untouched {z a b r : ℝ} (hz : 0 ≤ z) (hu : z ≤ 1) (hr : 0 ≤ r) :
    (z*b)^2 + (z*a)^2 + z^4*r ≤ z^2*(a^2+b^2+r) := by
  have h := mul_le_mul_of_nonneg_right
    (pow_le_pow_left₀ hz hu 2) (mul_nonneg (sq_nonneg z) hr)
  linarith

/-- The atom in a touched group has constant squared component p.
Here (1-p)*z = p, so the attenuated squared length is exactly z. -/
theorem atomLength (p z : ℝ) (hp : (1-p)*z = p) :
    p + (1-p)*z^2 = z := by
  have h := congrArg (fun x => x*z) hp
  dsimp at h
  linarith

theorem touched {ι : Type} (I : Finset ι) (v x : ι → ℝ)
    {z : ℝ} (hz : 0 ≤ z) (hv : ∑ i ∈ I, (v i)^2 = z) :
    (∑ i ∈ I, (-(v i)*(∑ j ∈ I, v j*x j))^2) ≤ z^2*∑ i ∈ I, (x i)^2 := by
  have h : (∑ i ∈ I, v i*x i)^2 ≤ (∑ i ∈ I, (v i)^2)*(∑ i ∈ I, (x i)^2) := by
    apply sum_sq_le_sum_mul_sum_of_sq_eq_mul I (fun i _ => sq_nonneg _)
    · exact fun i _ => sq_nonneg _
    · intro i _
      ring
  simp_rw [mul_pow, neg_sq, ← sum_mul]
  rw [hv] at h ⊢
  have ht := mul_le_mul_of_nonneg_left h hz
  linarith

/-- One tensor step, expressed on arrays after transforming their columns
and then their rows. Norm bounds compose without a dimension factor. -/
theorem tensorStep {ι κ : Type} (I : Finset ι) (K : Finset κ)
    (x y w : ι → κ → ℝ) {a b : ℝ}
    (h1 : ∀ j ∈ K, (∑ i ∈ I, (y i j)^2) ≤ a^2*(∑ i ∈ I, (x i j)^2))
    (h2 : ∀ i ∈ I, (∑ j ∈ K, (w i j)^2) ≤ b^2*(∑ j ∈ K, (y i j)^2)) :
    (∑ i ∈ I, ∑ j ∈ K, (w i j)^2) ≤ (a*b)^2*∑ i ∈ I, ∑ j ∈ K, (x i j)^2 := by
  have s := sum_le_sum h1
  rw [← mul_sum, sum_comm, sum_comm (s := K) (t := I)] at s
  have t := sum_le_sum h2
  rw [← mul_sum] at t
  have u := mul_le_mul_of_nonneg_left s (sq_nonneg b)
  linarith

/-- An inverse attenuation costs at most the cutoff degree factor,
with the denominator cleared. -/
theorem degreeCost {ι : Type} (I : Finset ι) (x : ι → ℝ) (d : ι → ℕ)
    (t : ℕ) {z : ℝ} (hz : 0 ≤ z) (hu : z ≤ 1)
    (hd : ∀ i ∈ I, d i ≤ t) :
    z^(2*t)*(∑ i ∈ I, (x i)^2) ≤ ∑ i ∈ I, (z^(d i)*x i)^2 := by
  rw [mul_sum]
  apply sum_le_sum
  intro i hi
  rw [mul_pow, Nat.mul_comm, pow_mul]
  exact mul_le_mul_of_nonneg_right
    (pow_le_pow_left₀ (pow_nonneg hz _) (pow_le_pow_of_le_one hz hu (hd i hi)) 2)
    (sq_nonneg _)

/-- Absolute coefficients pay only once for all the monomials. -/
theorem weightedTest {ι : Type} (I : Finset ι) (c y : ι → ℝ)
    {h r : ℝ} (hc : ∑ i ∈ I, |c i| ≤ h) (hr : 0 ≤ r)
    (hy : ∀ i ∈ I, |y i| ≤ r) :
    |∑ i ∈ I, c i*y i| ≤ h*r := by
  apply (abs_sum_le_sum_abs _ I).trans
  apply le_trans _ (mul_le_mul_of_nonneg_right hc hr)
  rw [sum_mul]
  apply sum_le_sum
  intro i hi
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (hy i hi) (abs_nonneg _)

theorem cellMass {w x : ℝ} (hw : 0 < w) (he : |w-2*x| ≤ w/4) :
    0 < x ∧ 3*w/8 ≤ x ∧ x ≤ 5*w/8 := by
  rcases abs_le.mp he with ⟨a,b⟩
  exact ⟨by linarith, by linarith, by linarith⟩

theorem layerShift {a w p : ℝ} (hw : 1 ≤ w) (he : |p-(a-3*w/4)| < 1/4) :
    (w ≤ a → 0 < p) ∧ (a ≤ w/2 → p < 0) := by
  rcases abs_lt.mp he with ⟨lo,hi⟩
  constructor <;> intro <;> linarith

#print axioms untouched
#print axioms atomLength
#print axioms touched
#print axioms tensorStep
#print axioms degreeCost
#print axioms weightedTest
#print axioms cellMass
#print axioms layerShift
end LocalPatterns
