import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HammingEndpoint
open Finset

def pos (a : ℝ) : ℝ := max a 0
def bit (a : Bool) : ℝ := if a then 1 else 0
def d (a b : Bool) : ℝ := if a = b then 0 else 1

/-- One reflection of a squared distance costs two nonnegative products. -/
theorem fold (u v c : ℝ) :
    (u-v)^2 - (|u-c|-|v-c|)^2 =
      4 * (pos (u-c) * pos (c-v) + pos (c-u) * pos (v-c)) := by
  unfold pos
  rcases le_total c u with h | h <;> rcases le_total c v with k | k
  · rw [abs_of_nonneg (by linarith : 0 ≤ u-c), abs_of_nonneg (by linarith : 0 ≤ v-c)]
    rw [max_eq_left (by linarith : 0 ≤ u-c), max_eq_right (by linarith : c-v ≤ 0),
      max_eq_right (by linarith : c-u ≤ 0), max_eq_left (by linarith : 0 ≤ v-c)]
    ring
  · rw [abs_of_nonneg (by linarith : 0 ≤ u-c), abs_of_nonpos (by linarith : v-c ≤ 0)]
    rw [max_eq_left (by linarith : 0 ≤ u-c), max_eq_left (by linarith : 0 ≤ c-v),
      max_eq_right (by linarith : c-u ≤ 0), max_eq_right (by linarith : v-c ≤ 0)]
    ring
  · rw [abs_of_nonpos (by linarith : u-c ≤ 0), abs_of_nonneg (by linarith : 0 ≤ v-c)]
    rw [max_eq_right (by linarith : u-c ≤ 0), max_eq_right (by linarith : c-v ≤ 0),
      max_eq_left (by linarith : 0 ≤ c-u), max_eq_left (by linarith : 0 ≤ v-c)]
    ring
  · rw [abs_of_nonpos (by linarith : u-c ≤ 0), abs_of_nonpos (by linarith : v-c ≤ 0)]
    rw [max_eq_right (by linarith : u-c ≤ 0), max_eq_left (by linarith : 0 ≤ c-v),
      max_eq_left (by linarith : 0 ≤ c-u), max_eq_right (by linarith : v-c ≤ 0)]
    ring

/-- A row of a diagonally dominant form is evaluated as a diagonal term
and an off-diagonal value in the interval [lo,hi]. -/
theorem margin (a : Bool) (diag lo hi off : ℝ)
    (h : hi-lo ≤ diag) (h1 : lo ≤ off) (h2 : off ≤ hi) :
    (a = false → diag * bit a + off ≤ hi) ∧
    (a = true → hi ≤ diag * bit a + off) := by
  cases a <;> simp [bit] <;> linarith

theorem orient (x y : Bool) (f g c : ℝ)
    (hx : (x = false → f ≤ c) ∧ (x = true → c ≤ f))
    (hy : (y = false → g ≤ c) ∧ (y = true → c ≤ g)) :
    (bit x-bit y)*(f-g) = d x y * (|f-c|+|g-c|) := by
  cases x <;> cases y <;> simp [bit, d] at *
  · rw [abs_of_nonpos (by linarith : f-c ≤ 0), abs_of_nonneg (by linarith : 0 ≤ g-c)]
    ring
  · rw [abs_of_nonneg (by linarith : 0 ≤ f-c), abs_of_nonpos (by linarith : g-c ≤ 0)]
    ring

variable {I J : Type} [Fintype I] [Fintype J]

/-- Collect every signed or rounded score at the same input bit. -/
theorem collect (T : ℝ) (x : I → ℝ) (w : J → ℝ) (b : J → I → ℝ) (z : J → ℝ)
    (hz : ∀ j, z j = ∑ i, b j i * x i) :
    (∑ i, x i * (T * x i - ∑ j, w j * b j i * z j)) =
      T * (∑ i, x i^2) - ∑ j, w j * (z j)^2 := by
  simp only [mul_sub, Finset.sum_sub_distrib, Finset.mul_sum]
  congr 1
  · apply Finset.sum_congr rfl
    intro i _
    ring
  · rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro j _
    rw [pow_two, ← mul_assoc, hz j, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    ring

/-- One pair of blocks can be joined without any path duplication. -/
theorem block (a b c e : Bool) :
    d a c + d b e - d (a ^^ b) (c ^^ e) = 2 * d a c * d b e := by
  cases a <;> cases b <;> cases c <;> cases e <;> norm_num [d]

/-- Flipping the heavy columns changes every output by the same bit.
No hypothesis on how the two control bits were generated. -/
theorem complement (x y : J → Bool) (a b : Bool) (h : ℝ) :
    (Fintype.card J : ℝ) * h - (∑ j, d (x j ^^ a) (y j ^^ b)) =
      (1 - d a b) * ((Fintype.card J : ℝ) * h - ∑ j, d (x j) (y j)) +
      d a b * ((Fintype.card J : ℝ) * (h - d a b) + ∑ j, d (x j) (y j)) := by
  have term (j : J) :
      d (x j ^^ a) (y j ^^ b) = d a b + (1 - 2 * d a b) * d (x j) (y j) := by
    cases a <;> cases b <;> cases x j <;> cases y j <;> norm_num [d]
  simp_rw [term]
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_const, nsmul_eq_mul,
    Finset.card_univ]
  cases a <;> cases b <;> simp [d] <;> ring

#print axioms fold
#print axioms margin
#print axioms orient
#print axioms collect
#print axioms block
#print axioms complement
end HammingEndpoint
