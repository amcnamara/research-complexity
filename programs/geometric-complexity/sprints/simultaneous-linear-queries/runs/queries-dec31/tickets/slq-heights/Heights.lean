import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The one-coordinate inequality (4) of heights.md.
    The data include only singleton means and two-bit intersections.
    There is no hypothesis about an underlying joint distribution. -/

namespace RowHeights

open Finset

def code (g : ℕ → ℝ) (n : ℕ) : ℝ :=
  ∑ j ∈ range n, (2:ℝ)^j * g j

def slope (L e : ℕ → ℝ) (n : ℕ) : ℝ :=
  ∑ j ∈ range n, L j * e j

def prev (L : ℕ → ℝ) (n : ℕ) : ℝ := ∑ j ∈ range n, L j

def cost (B L g : ℕ → ℝ) (P : ℕ → ℕ → ℝ) (n : ℕ) : ℝ :=
  ∑ j ∈ range n, (B j * g j + L j * code (fun i => P i j) j)

lemma powers (n : ℕ) : ∑ i ∈ range n, (2:ℝ)^i = 2^n - 1 := by
  induction n with
  | zero => simp
  | succ j ih => rw [sum_range_succ, ih, pow_succ]; ring

lemma pairBound (g : ℕ → ℝ) (P : ℕ → ℕ → ℝ) (j : ℕ)
    (lower : ∀ i < j, g i - P i j ≤ 1 - g j) :
    code g j - code (fun i => P i j) j ≤ (2^j - 1) * (1 - g j) := by
  unfold code
  rw [← sum_sub_distrib, ← powers, sum_mul]
  apply sum_le_sum
  intro i hi
  rw [← mul_sub]
  exact mul_le_mul_of_nonneg_left (lower i (mem_range.mp hi)) (by positivity)

/-- One new bit, with all previous digits compressed to scalar sums. -/
lemma step {k T H B L t g e x a y : ℝ}
    (hk : 0 ≤ k) (ht : 0 ≤ t) (ht' : t ≤ T)
    (hg : 0 ≤ g) (hg' : g ≤ 1) (he : e = 0 ∨ e = 1)
    (hy : 0 ≤ y) (hy' : x-y ≤ (k-1)*(1-g))
    (hB : B = 2*k*T+H) (hL : L = 2*B) (hn : 0 ≤ L) :
    (H + k*T) * |g-e| ≤
      (B*g+L*y) - (B*e+L*(a*e)) -
      (t+L*e) * (x+k*g-(a+k*e)) + t*(x-a) := by
  rcases he with hz | ho
  · rw [hz, sub_zero, abs_of_nonneg hg]
    have hc := mul_nonneg hn hy
    have hd := mul_nonneg (mul_nonneg hk (sub_nonneg.mpr ht')) hg
    linarith only [hc, hd, congrArg (fun b => b*g) hB]
  · rw [ho, abs_of_nonpos (sub_nonpos.mpr hg')]
    have hc := mul_le_mul_of_nonneg_left hy' hn
    have hd := mul_nonneg (mul_nonneg hk (add_nonneg ht (ht.trans ht')))
      (sub_nonneg.mpr hg')
    have hl : L = 2*B := hL
    linarith only [hc, hd, congrArg (fun b => b*(1-g)) hB,
      congrArg (fun b => b*(1-g)) hl]

/-- Arbitrary finite words, arbitrary local pair data satisfying only the
    two lower bounds used in the proof. Sum over input rows for (4). -/
theorem tangent (n : ℕ) (B L g e : ℕ → ℝ) (H : ℝ) (P : ℕ → ℕ → ℝ)
    (hb : ∀ j, B j = 2 * 2^j * prev L j + H)
    (hl : ∀ j, L j = 2 * B j) (hn : ∀ j, 0 ≤ L j)
    (hg : ∀ j, 0 ≤ g j ∧ g j ≤ 1)
    (he : ∀ j, e j = 0 ∨ e j = 1)
    (hp : ∀ i j, i < j → 0 ≤ P i j ∧ g i - P i j ≤ 1 - g j) :
    ∑ j ∈ range n, (H + 2^j * prev L j) * |g j - e j| ≤
      cost B L g P n - cost B L e (fun i j => e i * e j) n -
      slope L e n * (code g n - code e n) := by
  induction n with
  | zero => simp [cost, slope, code]
  | succ j ih =>
    have ht : 0 ≤ slope L e j := by
      apply sum_nonneg
      intro i _
      apply mul_nonneg (hn i)
      rcases he i with h | h <;> simp [h]
    have ht' : slope L e j ≤ prev L j := by
      apply sum_le_sum
      intro i _
      rcases he i with h | h <;> simp [h, hn i]
    have hy : 0 ≤ code (fun i => P i j) j := by
      apply sum_nonneg
      intro i hi
      exact mul_nonneg (by positivity) (hp i j (mem_range.mp hi)).1
    have addend := step (by positivity : (0:ℝ) ≤ 2^j) ht ht'
      (hg j).1 (hg j).2 (he j) hy (pairBound g P j (fun i h => (hp i j h).2))
      (hb j) (hl j) (hn j) (a := code e j)
    have prod : code (fun i => e i * e j) j = code e j * e j := by
      unfold code
      simp only [sum_mul, mul_assoc]
    have expand (z : ℕ → ℝ) : code z (j+1) = code z j + 2^j*z j :=
      sum_range_succ _ j
    have more (z : ℕ → ℝ) (p : ℕ → ℕ → ℝ) :
        cost B L z p (j+1) = cost B L z p j + (B j*z j+L j*code (fun i => p i j) j) :=
      sum_range_succ _ j
    have st : slope L e (j+1) = slope L e j + L j * e j := sum_range_succ _ j
    rw [sum_range_succ, more, more, st, expand g, expand e, prod]
    linarith only [ih, addend]

/-- At unit mass, the excess second moment pays at least the mass away
    from the selected integer address, apart from the linear variation. -/
theorem address {ι : Type*} (S : Finset ι) (h m off : ι → ℝ) (a b : ℝ)
    (hn : ∀ i ∈ S, 0 ≤ m i) (total : ∑ i ∈ S, m i = 1)
    (mean : ∑ i ∈ S, h i * m i = b)
    (gap : ∀ i ∈ S, off i ≤ (h i - a)^2) :
    (∑ i ∈ S, off i * m i) + 2*a*(b-a) ≤ (∑ i ∈ S, h i^2 * m i) - a^2 := by
  have hs : ∑ i ∈ S, off i * m i ≤
      ∑ i ∈ S, (h i^2 * m i - 2*a*(h i*m i) + a^2*m i) := by
    apply sum_le_sum
    intro i hi
    linarith only [mul_le_mul_of_nonneg_right (gap i hi) (hn i hi)]
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, total, mean] at hs
  linarith

/-- A pair table can change the independent product by at most the
    expected mismatch to any fixed fractional digit g. -/
theorem pairError {a b p g : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1)
    (hg : 0 ≤ g) (hg' : g ≤ 1) (p0 : 0 ≤ p) (p1 : p ≤ a)
    (p2 : p ≤ b) (p3 : a+b-1 ≤ p) :
    |p-a*b| ≤ a*(1-g)+(1-a)*g := by
  have hc : |p-a*b| ≤ a*(1-a) := by
    rw [abs_le]
    constructor
    · linarith only [mul_nonneg (sub_nonneg.mpr ha') p0,
        mul_le_mul_of_nonneg_left p3 ha]
    · linarith only [mul_le_mul_of_nonneg_left p1 (sub_nonneg.mpr ha'),
        mul_le_mul_of_nonneg_left p2 ha]
  apply hc.trans
  linarith only [sq_nonneg (a-g), mul_nonneg hg (sub_nonneg.mpr hg')]

#print axioms tangent
#print axioms address
#print axioms pairError

end RowHeights
