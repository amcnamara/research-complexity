import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Algebraic parts of the clipped mask test. The fourth moments,
    geometric subdivision and application to exposed faces are hand proofs. -/
namespace MaskExchange
open Finset

/-- Conditional masses at a fixed label and pair.
    a and b bound absolute mask and parity biases, respectively. -/
theorem cell (r t x y a b : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hr : 2 * r ≤ 1 + a) (ht : 2 * t ≤ 1 + a)
    (hp : 2 * (x + y) ≤ 1 + b) (ha : 0 ≤ a) (ha' : a ≤ 1) (hb' : b ≤ 1) :
    2 * (r * x + t * y) - 1 ≤ a * b := by
  nlinarith [mul_le_mul_of_nonneg_right hr hx,
    mul_le_mul_of_nonneg_right ht hy,
    mul_le_mul_of_nonneg_left hp (show 0 ≤ 1 + a by linarith),
    mul_nonneg (sub_nonneg.mpr ha') (sub_nonneg.mpr hb')]

/-- A dense rectangle has simultaneous bounds at both scales, in a
    form with square roots cleared. Let x = AB. -/
theorem scales (x A B C : ℝ) (hx : x = A * B)
    (hB : 0 < B) (small : x^2 ≤ C * A)
    (large : x^2 ≤ C * B) :
    (A * B)^2 ≤ C * A ∧ A * x ≤ C := by
  constructor
  · rwa [← hx]
  · apply le_of_mul_le_mul_right _ hB
    calc
      A * x * B = x^2 := by rw [hx]; ring
      _ ≤ C * B := large

variable {I W : Type} [Fintype I] [Fintype W]

/-- Clipping each nonnegative term separately covers a unit entry.
    There is no upper bound on the total. -/
theorem cover (a : I → ℝ) (hn : ∀ i, 0 ≤ a i) (h : 1 ≤ ∑ i, a i) :
    1 ≤ ∑ i, min 1 (a i) := by
  by_cases hex : ∃ i, 1 ≤ a i
  · obtain ⟨i, hi⟩ := hex
    calc
      (1 : ℝ) = min 1 (a i) := (min_eq_left hi).symm
      _ ≤ ∑ j, min 1 (a j) :=
        single_le_sum (f := fun j => min 1 (a j))
          (fun j _ => le_min zero_le_one (hn j)) (mem_univ i)
  · have he : ∀ i, min 1 (a i) = a i :=
      fun i => min_eq_right (le_of_not_ge fun hi => hex ⟨i, hi⟩)
    simpa only [he] using h

/-- The equality forcing payment by partners on precisely the target zeros. -/
theorem payment (u d : I → ℝ) (h : (∑ i, u i * d i) = 0) :
    (∑ i, u i * max 0 (d i)) = ∑ i, u i * max 0 (-d i) := by
  rw [← sub_eq_zero, ← sum_sub_distrib]
  apply Eq.trans _ h
  refine sum_congr rfl fun i _ => ?_
  rcases le_total 0 (d i) with hi | hi
  · rw [max_eq_right hi, max_eq_left (neg_nonpos.mpr hi)]
    ring
  · rw [max_eq_left hi, max_eq_right (neg_nonneg.mpr hi)]
    ring

/-- The individual loss is bounded by the *same* negative column.
    If the column is tight on the row, all such losses vanish. -/
theorem sameColumn (u v z : I → ℝ) (hu : ∀ i, 0 ≤ u i)
    (hv : ∀ i, 0 ≤ v i) (hz : ∀ i, 0 ≤ z i) :
    (∑ i, u i * max 0 (-(z i - v i))) ≤ ∑ i, u i * v i := by
  refine sum_le_sum fun i _ => mul_le_mul_of_nonneg_left ?_ (hu i)
  exact max_le (hv i) (by linarith [hz i])

/-- Summing product tests. a and b are the hit and miss masses of
    the clipped terms, q is the *actual* payment on the zeros. -/
theorem sumTests (a b : I → ℝ) (h q k err : ℝ)
    (hk : 0 ≤ k) (hits : h ≤ ∑ i, a i) (miss : (∑ i, b i) ≤ q)
    (test : ∀ i, a i ≤ k * b i + err) :
    h ≤ k * q + Fintype.card I * err := by
  calc
    h ≤ ∑ i, a i := hits
    _ ≤ ∑ i, (k * b i + err) := sum_le_sum fun i _ => test i
    _ = k * (∑ i, b i) + Fintype.card I * err := by
      rw [sum_add_distrib, ← mul_sum, sum_const, card_univ, nsmul_eq_mul]
    _ ≤ _ := add_le_add_right (mul_le_mul_of_nonneg_left miss hk) _

/-- A mixture over target zeros bounds the two signed readings on
    every negative contact, even after a separate choice per word. -/
theorem paired (f z h q : W → ℝ) (a : ℝ)
    (lhs : 0 ≤ ∑ w, f w * (q w + h w))
    (rhs : 0 ≤ ∑ w, (z w - f w) * q w)
    (gain : a ≤ -(∑ w, f w * h w)) :
    a ≤ (∑ w, f w * q w) ∧ (∑ w, f w * q w) ≤ ∑ w, z w * q w := by
  simp only [mul_add, sum_add_distrib] at lhs
  simp only [sub_mul, sum_sub_distrib] at rhs
  constructor <;> linarith

#print axioms cell
#print axioms scales
#print axioms cover
#print axioms payment
#print axioms sameColumn
#print axioms sumTests
#print axioms paired

end MaskExchange
