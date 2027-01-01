import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! The Boolean-ring step of the capped hit certificate.
An additive functional may be extended arbitrarily off the truncated space.
Only the squares displayed in the hypotheses are needed. -/
namespace CappedHits
open Finset

variable {A I : Type*} [CommRing A] [DecidableEq I]

omit [DecidableEq I] in
theorem oneHit (X : I → A) (e : ∀ i, X i ^ 2 = X i)
    (L : A →+ ℝ) (W : Finset I) (q : A)
    (h : ∀ i ∈ W, 0 ≤ L ((X i * q)^2)) :
    0 ≤ L ((∑ i ∈ W, X i) * q^2) := by
  rw [sum_mul, map_sum]
  apply sum_nonneg
  intro i hi
  simpa only [mul_pow, e] using h i hi

theorem twoHits (X : I → A) (e : ∀ i, X i ^ 2 = X i)
    (L : A →+ ℝ) (W : Finset I) (q : A)
    (h : ∀ i ∈ W, ∀ j ∈ W.erase i, 0 ≤ L ((X j * (X i * q))^2)) :
    0 ≤ L ((∑ i ∈ W, X i) * ((∑ i ∈ W, X i) - 1) * q^2) := by
  rw [sum_mul, sum_mul, map_sum]
  apply sum_nonneg
  intro i hi
  have step := oneHit X e L (W.erase i) (X i * q) (h i hi)
  rw [sum_erase_eq_sub hi, mul_pow, e i] at step
  have eq (x : A) : X i * (x - 1) * q^2 = (x - X i) * (X i * q^2) := by
    linear_combination q^2 * e i
  rw [eq]
  exact step

theorem threeHits (X : I → A) (e : ∀ i, X i ^ 2 = X i)
    (L : A →+ ℝ) (W : Finset I) (q : A)
    (h : ∀ i ∈ W, ∀ j ∈ W.erase i, ∀ l ∈ (W.erase i).erase j,
      0 ≤ L ((X l * (X j * (X i * q)))^2)) :
    0 ≤ L ((∑ i ∈ W, X i) * ((∑ i ∈ W, X i) - 1) * ((∑ i ∈ W, X i) - 2) * q^2) := by
  rw [sum_mul, sum_mul, sum_mul, map_sum]
  apply sum_nonneg
  intro i hi
  have step := twoHits X e L (W.erase i) (X i * q) (h i hi)
  rw [sum_erase_eq_sub hi, mul_pow, e i] at step
  have eq (x : A) : X i * (x - 1) * (x - 2) * q^2 =
      (x - X i) * (x - X i - 1) * (X i * q^2) := by
    linear_combination ((2*x-X i-2)*q^2) * e i
  rw [eq]
  exact step

/-- Apply (twice) the interval identity to an arbitrary optional subword.
The cap only involves the full label set. -/
theorem cappedHit {J : Type*} (X : I → A) (e : ∀ i, X i ^ 2 = X i)
    (L : A →+ ℝ) (D W : Finset I) (sub : W ⊆ D)
    (s q x : A) (hx : x = ∑ i ∈ W, X i)
    (T : Finset J) (a b : J → A)
    (interval : (x-1)*(x-2)*(1-x*q^2) =
      ∑ j ∈ T, (x * (a j)^2 + (s-x) * (b j)^2))
    (left : ∀ j ∈ T, ∀ i ∈ W, 0 ≤ L ((X i * a j)^2))
    (right : ∀ j ∈ T, ∀ i ∈ D \ W, 0 ≤ L ((X i * b j)^2))
    (cap : ∀ j ∈ T, 0 ≤ L ((s - ∑ i ∈ D, X i) * (b j)^2))
    (triple : ∀ i ∈ W, ∀ j ∈ W.erase i, ∀ l ∈ (W.erase i).erase j,
      0 ≤ L ((X l * (X j * (X i * q)))^2)) :
    0 ≤ L ((x-1)*(x-2)) := by
  have eq : (x-1)*(x-2) =
      (x-1)*(x-2)*(1-x*q^2) + x*(x-1)*(x-2)*q^2 := by ring
  rw [eq, interval, map_add, map_sum]
  refine add_nonneg (sum_nonneg ?_) ?_
  · intro j hj
    have split : s-x = (s - ∑ i ∈ D, X i) + ∑ i ∈ D \ W, X i := by
      rw [sum_sdiff_eq_sub sub, hx]
      ring
    rw [map_add, split, add_mul, map_add, hx]
    exact add_nonneg (oneHit X e L W _ (left j hj))
      (add_nonneg (cap j hj) (oneHit X e L (D \ W) _ (right j hj)))
  · rw [hx]
    exact threeHits X e L W q triple


/-- The gap is exactly where the auxiliary multiplier must reverse its sign. -/
theorem gapSign (x R c : ℝ) (pos : 0 < c)
    (small : x ≤ 1 → R ≤ c) (big : 2 ≤ x → R ≤ c)
    (mid : 1 ≤ x → x ≤ 2 → c ≤ R) :
    0 ≤ (x-1)*(x-2)*(1-R/c) := by
  rcases le_total x 1 with hl | hl
  · exact mul_nonneg (mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith))
      (sub_nonneg.mpr ((div_le_one pos).mpr (small hl)))
  rcases le_total x 2 with hu | hu
  · exact mul_nonneg_of_nonpos_of_nonpos
      (mul_nonpos_of_nonneg_of_nonpos (by linarith) (by linarith))
      (sub_nonpos.mpr ((one_le_div pos).mpr (mid hl hu)))
  exact mul_nonneg (mul_nonneg (by linarith) (by linarith))
    (sub_nonneg.mpr ((div_le_one pos).mpr (big hu)))

/-- Unscaled integer loss on the grid, after all errors have been charged. -/
theorem exactLoss (v : ℤ) (M count opt est eps val : ℝ)
    (hm : 0 < M) (hc : 0 ≤ count)
    (precision : 3 * count * eps * M < 1)
    (readout : opt ≤ est + eps) (accept : est ≤ 2 * eps)
    (mom : 0 ≤ val) (loss : val ≤ v / M + count * opt) :
    0 ≤ v := by
  have close : count * opt ≤ count * (3*eps) :=
    mul_le_mul_of_nonneg_left (by linarith) hc
  have hg : -(3 * count * eps) ≤ (v : ℝ) / M := by linarith
  have hgt : (-1 : ℝ) < (v : ℝ) := by
    have := (le_div_iff₀ hm).mp hg
    linarith
  by_contra! bad
  have neg : v ≤ -1 := by simpa using Int.le_sub_one_of_lt bad
  have realNeg : (v : ℝ) ≤ ↑(-1 : ℤ) := Int.cast_le.mpr neg
  rw [Int.cast_neg, Int.cast_one] at realNeg
  exact not_lt.mpr realNeg hgt

/-- Zero parabolic excess forces the old excess and the linked bit.
Both orientations are covered, including the shortest segment. -/
theorem vertexBit (a t u b : ℝ)
    (bounds : -a ≤ t ∧ t ≤ a)
    (old : 0 ≤ u) (contact : u + a^2 - t^2 = 0)
    (bit : 0 ≤ b ∧ b ≤ 1) (l : 2*b ≤ a + t) (r : 2*(1-b) ≤ a - t) :
    u = 0 ∧ ((t = a ∧ b = 1) ∨ (t = -a ∧ b = 0)) := by
  have h : 0 ≤ (a-t)*(a+t) := mul_nonneg (by linarith [bounds.2]) (by linarith [bounds.1])
  have hu : u = 0 := by nlinarith
  refine ⟨hu, ?_⟩
  have hp : (a-t)*(a+t) = 0 := by nlinarith
  rcases mul_eq_zero.mp hp with ht | ht
  · left
    constructor <;> linarith [bit.2]
  · right
    constructor <;> linarith [bit.1]

theorem feasibleBit (a t b : ℝ) (half : 1 ≤ a)
    (sign : (t = a ∧ b = 1) ∨ (t = -a ∧ b = 0)) :
    2*b ≤ a + t ∧ 2*(1-b) ≤ a - t := by
  rcases sign with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> constructor <;> linarith

#print axioms feasibleBit
#print axioms gapSign
#print axioms exactLoss
#print axioms vertexBit
#print axioms oneHit
#print axioms twoHits
#print axioms threeHits
#print axioms cappedHit
end CappedHits
