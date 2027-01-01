import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A positive supply at every comparison gives a linear way to insist on
    exact bits only at contact. All branch occurrences use the same flow. -/
namespace ForcedBits
open Finset

variable {I B : Type} [Fintype I] [Fintype B]

/-- Scalar projection of the polar comparison lift, at any direction. -/
theorem gap (m : I → B → I → ℝ) (s l : I → B → ℝ) (y : I → ℝ)
    (flow : ∀ j, (∑ b, s j b) = 1 + ∑ i, ∑ b, s i b * m i b j) :
    (∑ i, y i) - (∑ i, ∑ b, s i b * l i b) =
      ∑ i, ∑ b, s i b * (y i - l i b - ∑ j, m i b j * y j) := by
  have term (i : I) :
      (∑ b, s i b * (y i - l i b - ∑ j, m i b j * y j)) =
      y i + (∑ j, ∑ b, s j b * (m j b i * y i)) -
        (∑ b, s i b * l i b) - (∑ j, ∑ b, s i b * (m i b j * y j)) := by
    simp_rw [mul_sub, sum_sub_distrib, mul_sum]
    rw [sum_comm (s := (univ : Finset B)) (t := (univ : Finset I)),
        ← sum_mul, flow, add_mul, one_mul]
    simp_rw [sum_mul, mul_assoc]
  simp_rw [term, sum_sub_distrib, sum_add_distrib]
  rw [sum_comm (f := fun i j => ∑ b, s j b * (m j b i * y i))]
  ring

/-- A lower bound on one flow forces zero gap at contact. -/
theorem force (s g : I → B → ℝ) (hs : ∀ i b, 0 ≤ s i b)
    (hg : ∀ i b, 0 ≤ g i b)
    (hz : (∑ i, ∑ b, s i b * g i b) = 0)
    (i : I) (b : B) {a : ℝ} (ha : 0 < a) (h : a ≤ s i b) :
    g i b = 0 := by
  have nn : ∀ j c, 0 ≤ s j c * g j c :=
    fun j c => mul_nonneg (hs j c) (hg j c)
  have hu := single_le_sum (f := fun j => ∑ c, s j c * g j c)
    (fun j _ => sum_nonneg (fun c _ => nn j c)) (mem_univ i)
  have hv := single_le_sum (f := fun c => s i c * g i c)
    (fun c _ => nn i c) (mem_univ b)
  rw [hz] at hu
  exact le_antisymm (nonpos_of_mul_nonpos_right (hv.trans hu) (ha.trans_le h)) (hg i b)

/-- Two zero-branch flows suffice, including an inactive scale. -/
theorem bit (A t p : ℝ) (hp : 0 ≤ p) (hp' : p ≤ 1)
    (hz : 0 < 1 - p → t = 0) (ho : 0 < p → A - t = 0) :
    t = A * p ∧ (0 < A → p = 0 ∨ p = 1) := by
  rcases hp.eq_or_lt with h | h
  · simp [← h, hz (by linarith)]
  rcases hp'.eq_or_lt with e | e
  · simp [e, sub_eq_zero.mp (ho h)]
  have z := hz (by linarith)
  have a := sub_eq_zero.mp (ho h)
  rw [a, z]
  simp

/-- Given the first nonzero integer reading, admissibility forces the
    sign to survive even a different residual at the touching normal. -/
theorem first (d : ℤ) (A test err remainder old q : ℝ)
    (hd : d ≠ 0) (ha : 0 < A) (hq : 0 < q)
    (hw : 0 ≤ test) (he : test = (d : ℝ) + err) (hb : err < 1)
    (hr : -A < remainder) (h : q * old = A * d + remainder) :
    0 < old := by
  have hp : 1 ≤ d := by
    by_contra h'
    have hn : d ≤ -1 := by omega
    have : (d : ℝ) ≤ -1 := by exact_mod_cast hn
    linarith
  have hp' : (1 : ℝ) ≤ d := by exact_mod_cast hp
  have hx := mul_le_mul_of_nonneg_left hp' ha.le
  exact pos_of_mul_pos_right (show 0 < q * old by linarith) hq.le

#print axioms gap
#print axioms force
#print axioms bit
#print axioms first
end ForcedBits
