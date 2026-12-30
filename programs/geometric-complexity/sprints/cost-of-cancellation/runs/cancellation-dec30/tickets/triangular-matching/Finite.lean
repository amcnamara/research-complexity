import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/- A, t and a are the base, distance to a same-set neighbor, and current
   price digit scale. Products with nonnegative row factors are clipped at
   the source. The combinatorial choice of prices is outside these lemmas. -/
namespace MatchingFinite

open Finset

theorem oneSide {A t p : ℝ} (ha : 0 < A) (ht : A ≤ t)
    (contact : p * t ≤ 2 + t / A) : p ≤ 3/A := by
  have h : 1 ≤ t / A := (one_le_div ha).mpr ht
  apply le_of_mul_le_mul_right _ (ha.trans_le ht)
  rw [div_mul_eq_mul_div]
  linarith [show 3*t/A = 3*(t/A) by ring]

theorem neighbors {A t t' g x : ℝ} (ha : 0 < A) (ht : A ≤ t) (ht' : A ≤ t')
    (right : g*t ≤ x*t + 2 + t/A)
    (left : g*(-t') ≤ x*(-t') + 2 + t'/A) :
    |g-x| ≤ 3/A := by
  have r := oneSide (p := g-x) ha ht (by linarith)
  have l := oneSide (p := x-g) ha ht' (by linarith)
  exact abs_le.mpr ⟨by linarith, r⟩

variable {ι : Type*} [Fintype ι]

theorem dotError {A a : ℝ} (hs : 0 < a)
    (v g : ι → ℝ) (slope : ∀ i, |g i| ≤ 3/A) (gap : ∀ i, |v i| ≤ 2*a) :
    |∑ i, v i * g i| ≤ 6 * (Fintype.card ι : ℝ) * a / A := by
  apply (abs_sum_le_sum_abs _ _).trans
  have h : (∑ i, |v i * g i|) ≤ ∑ _i : ι, (2*a)*(3/A) := by
    apply sum_le_sum
    intro i _
    rw [abs_mul]
    exact mul_le_mul (gap i) (slope i) (abs_nonneg _) (by linarith)
  apply h.trans
  simp only [sum_const, nsmul_eq_mul, card_univ]
  exact le_of_eq (by ring)

/-- The three possible discrepancies are the output errors, imperfect
    slope at the marked price, and addition of the removed negative mass.
    The target's exact slack also has a bounded lower-digit residual. -/
theorem normalized {A a D e1 e2 p r t s : ℝ} (ha : 0 < A) (hs : A ≤ a)
    (first : |e1| ≤ 1) (second : |e2| ≤ 1)
    (slope : |p| ≤ 6*D*a/A) (clip : |r| ≤ 2*a/A)
    (tail : |t| ≤ 2*D*a/A) :
    |(a*s+t+e1-e2-p+r)/a - s| ≤ (8*D+4)/A := by
  have hpos := ha.trans_le hs
  have h1 := abs_le.mp first
  have h2 := abs_le.mp second
  have h3 := abs_le.mp slope
  have h4 := abs_le.mp clip
  have h5 := abs_le.mp tail
  have small : 1 ≤ a/A := (one_le_div ha).mpr hs
  have eq : ((8*D+4)/A)*a = 2*D*a/A + 6*D*a/A + 2*a/A + 2*(a/A) := by ring
  rw [abs_le]
  constructor
  · rw [le_sub_iff_add_le, le_div_iff₀ hpos, add_mul, neg_mul, eq]
    linarith
  · rw [sub_le_iff_le_add, div_le_iff₀ hpos, add_mul, eq]
    linarith

#print axioms MatchingFinite.neighbors
#print axioms MatchingFinite.dotError
#print axioms MatchingFinite.normalized

end MatchingFinite
