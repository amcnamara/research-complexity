import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PositiveCorrections
open Finset

/-- Applying the coefficient test to an arbitrary signed weight
written as a linear combination of free monomials. -/
theorem coefficientTest {ι : Type} (I : Finset ι) (c p : ι → ℝ)
    {B ε : ℝ} (hb : ∑ i ∈ I, |c i| ≤ B)
    (hp : ∀ i ∈ I, |p i| ≤ ε) (he : 0 ≤ ε) :
    |∑ i ∈ I, c i*p i| ≤ B*ε := by
  apply (abs_sum_le_sum_abs _ I).trans
  apply le_trans _ (mul_le_mul_of_nonneg_right hb he)
  rw [sum_mul]
  apply sum_le_sum
  intro i hi
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (hp i hi) (abs_nonneg _)

/-- Some node of an interpolation formula must have large magnitude
even when all the observations have small additive errors. -/
theorem witness {ι : Type} (I : Finset ι) (c p data : ι → ℝ)
    {B ε t : ℝ} (hb : ∑ i ∈ I, |c i| ≤ B)
    (hp : ∀ i ∈ I, |p i - data i| ≤ ε) (he : 0 ≤ ε) (ht : 0 ≤ t)
    (hw : B*(ε+t) < |∑ i ∈ I, c i*p i|) :
    ∃ i ∈ I, t < |data i| := by
  by_contra! hn
  apply not_le.mpr hw
  apply coefficientTest I c p hb _ (add_nonneg he ht)
  intro i hi
  have h := (abs_add_le (p i-data i) (data i)).trans (add_le_add (hp i hi) (hn i hi))
  rwa [sub_add_cancel] at h

/-- Positive mass follows even if the approximating density has errors
of both signs. The two losses are off-event mass and the negative part. -/
theorem positiveMass {x y neg out a b t : ℝ}
    (eq : x = y-neg+out) (hy : 0 ≤ y) (hn : 0 ≤ neg)
    (hneg : neg ≤ a) (hout : |out| ≤ b) (ht : t+a+b ≤ |x|) :
    t ≤ y := by
  have h := abs_add_le (y-neg) out
  have hs := abs_sub y neg
  rw [abs_of_nonneg hy, abs_of_nonneg hn] at hs
  rw [eq] at ht
  linarith

/-- A finite version of the power-transfer step with integer exponents.
The exponent on the right is q+d. -/
theorem upgradePoint {x w p M h : ℝ} (q d : ℕ)
    (hx : 0 ≤ x) (hw : 0 ≤ w) (hp : 0 ≤ p)
    (hm : 0 ≤ M) (hh : 0 ≤ h) (hd : w ≤ M*p) :
    h^d * (w*x^q) ≤ h^(q+d)*w + M*(p*x^(q+d)) := by
  rcases le_total x h with hxh|hhx
  · have hs := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hx hxh q) hw
    have hu := mul_le_mul_of_nonneg_left hs (pow_nonneg hh d)
    have hpos := mul_nonneg hm (mul_nonneg hp (pow_nonneg hx (q+d)))
    simp only [pow_add] at *
    linarith
  · have hs := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hh hhx d)
      (mul_nonneg hw (pow_nonneg hx q))
    have hu := mul_le_mul_of_nonneg_right hd (pow_nonneg hx (q+d))
    have hpos := mul_nonneg (pow_nonneg hh (q+d)) hw
    simp only [pow_add] at *
    linarith

theorem upgradeMass {ι : Type} (I : Finset ι) (x w p : ι → ℝ) (q d : ℕ)
    {M h : ℝ} (hx : ∀ i ∈ I, 0 ≤ x i) (hw : ∀ i ∈ I, 0 ≤ w i)
    (hp : ∀ i ∈ I, 0 ≤ p i) (hm : 0 ≤ M) (hh : 0 ≤ h)
    (hd : ∀ i ∈ I, w i ≤ M*p i)
    (mass : ∑ i ∈ I, w i ≤ 2) (low : 3*h^q ≤ ∑ i ∈ I, w i*x i^q) :
    h^(q+d) ≤ M * ∑ i ∈ I, p i*x i^(q+d) := by
  have h1 := sum_le_sum (s := I) (fun i hi =>
    upgradePoint q d (hx i hi) (hw i hi) (hp i hi) hm hh (hd i hi))
  rw [← mul_sum, sum_add_distrib, ← mul_sum, ← mul_sum] at h1
  have h2 := mul_le_mul_of_nonneg_left low (pow_nonneg hh d)
  have h3 := mul_le_mul_of_nonneg_left mass (pow_nonneg hh (q+d))
  rw [pow_add h] at h1 h3 ⊢
  linarith

theorem twoMoments {ι : Type} (I : Finset ι) (p y : ι → ℝ)
    (hp : ∀ i ∈ I, 0 ≤ p i) :
    (∑ i ∈ I, p i*y i)^2 ≤ (∑ i ∈ I, p i)*(∑ i ∈ I, p i*(y i)^2) := by
  apply sum_sq_le_sum_mul_sum_of_sq_eq_mul I hp
  · exact fun i hi => mul_nonneg (hp i hi) (sq_nonneg _)
  · intro i _
    ring

/-- On the exceptional event, fourth moment versus first moment.
The weights need not be normalized. -/
theorem fourth {ι : Type} (I : Finset ι) (p y : ι → ℝ)
    (hp : ∀ i ∈ I, 0 ≤ p i) :
    (∑ i ∈ I, p i*y i)^4 ≤ (∑ i ∈ I, p i)^3*(∑ i ∈ I, p i*(y i)^4) := by
  have h1 := twoMoments I p y hp
  have h2 := twoMoments I p (fun i => (y i)^2) hp
  simp_rw [← pow_mul, show 2*2 = 4 by rfl] at h2
  have h3 := pow_le_pow_left₀ (sq_nonneg _) h1 2
  have h4 := mul_le_mul_of_nonneg_left h2 (sq_nonneg (∑ i ∈ I, p i))
  linarith

theorem rareMass {ι : Type} (I : Finset ι) (p y : ι → ℝ)
    (hp : ∀ i ∈ I, 0 ≤ p i) (total : ℝ) (h0 : 0 ≤ total)
    (ht : total/2 ≤ ∑ i ∈ I, p i*y i) :
    total^4 ≤ 16*(∑ i ∈ I, p i)^3*(∑ i ∈ I, p i*(y i)^4) := by
  have hm := pow_le_pow_left₀ (by linarith : 0 ≤ total/2) ht 4
  have hf := fourth I p y hp
  linarith

/-- Accounting for the extra signed words and seam biases. -/
theorem replace (P S : ℤ) (D : ℕ) :
    2*(3*(P+S^(2*D)*(2*P+1))+2)-1 = 3*(1+2*S^(2*D))*(2*P+1) := by
  ring

theorem answer (P S : ℤ) (D : ℕ) :
    0 < 3*(P+S^(2*D)*(2*P+1))+2 ↔ 0 < 2*P+1 := by
  have h1 : 0 ≤ S^(2*D) := by
    rw [mul_comm, pow_mul]
    exact sq_nonneg _
  have h2 : 0 < 3*(1+2*S^(2*D)) := by linarith
  have h3 := replace P S D
  constructor
  · intro h
    by_contra! hneg
    have hh := mul_nonpos_of_nonneg_of_nonpos h2.le hneg
    have ht : 1 ≤ 3*(P+S^(2*D)*(2*P+1))+2 := h
    linarith
  · intro h
    have hh := mul_pos h2 h
    linarith

theorem bothCharges (P : ℤ) : 3*P+2 ≠ 0 ∧ 1-(3*P+2) ≠ 0 := by
  rcases le_or_gt 0 P with h|h
  · constructor <;> intro hn <;> linarith
  · have hl : P + 1 ≤ 0 := h
    constructor <;> intro hn <;> linarith

theorem filterSign {z A : ℤ} (hz : z ≠ 0) (hA : 1 ≤ A) :
    0 < 1+2*A*z ↔ 0 < z := by
  rcases lt_or_gt_of_ne hz with h|h
  · have ht : z+1 ≤ 0 := h
    have hs := mul_le_mul_of_nonneg_left (show z ≤ -1 by linarith) (show 0 ≤ A by linarith)
    constructor <;> intro <;> linarith
  · have hs := mul_pos (show 0 < A by linarith) h
    constructor <;> intro <;> linarith

#print axioms coefficientTest
#print axioms witness
#print axioms positiveMass
#print axioms upgradePoint
#print axioms upgradeMass
#print axioms twoMoments
#print axioms fourth
#print axioms rareMass
#print axioms replace
#print axioms answer
#print axioms bothCharges
#print axioms filterSign
end PositiveCorrections
