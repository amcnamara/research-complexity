import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace SliceRecords
open Finset

/-- Sparse test sectors. With no selector, every payload size is allowed.
    With one selector, only prefixes with the correct count are allowed.
    Here loss is rank cost minus the square of the payload size. -/
def gap (l u s z loss : ℝ) : ℝ :=
  u^2 - 2*u*s + 2*l*(1-z)*u + loss + 4*l^2*z*(z-1)

theorem noSelector {l u s : ℝ} (hu : 0 ≤ u) (hs : s ≤ l) :
    gap l u s 0 0 = 0 ↔ u = 0 := by
  unfold gap
  constructor
  · intro h
    have h' : u^2 = 0 := by nlinarith [mul_nonneg hu (sub_nonneg.mpr hs)]
    nlinarith
  · intro h
    rw [h]
    ring

theorem oneSelector {l u s loss : ℝ} (h : s^2 ≤ loss) :
    gap l u s 1 loss = 0 ↔ loss = s^2 ∧ u = s := by
  unfold gap
  constructor
  · intro he
    have sq : (u-s)^2 = 0 := by nlinarith [sq_nonneg (u-s)]
    constructor <;> nlinarith
  · rintro ⟨rfl,rfl⟩
    ring

theorem moreSelectors {l u s z cost : ℝ}
    (hl : 0 < l) (hz : 2 ≤ z) (lo : 0 ≤ s) (hi : s ≤ l)
    (hu : u ≤ 2*l) (hc : 0 ≤ cost) : 0 < gap l u s z cost := by
  have neg : 0 ≤ 2*l*(z-1)*(2*l-u) :=
    mul_nonneg (mul_nonneg (by linarith) (by linarith)) (by linarith)
  have rest : 0 ≤ 4*l^2*((z-1)^2-1) :=
    mul_nonneg (by nlinarith) (by nlinarith)
  unfold gap
  nlinarith only [sq_nonneg (u-s), neg, rest, hc, sq_pos_of_pos hl,
    mul_nonneg (sub_nonneg.mpr hi) (add_nonneg lo (le_of_lt hl))]

/-- Missing one index from the prefix constraint loses at most two
    adjacent differences. Whenever both endpoints are known this is
    the exact individual-symbol constraint. -/
theorem adjacent {x y z b c d : ℝ}
    (now : c+y-x = d*(b+z-x)) (before : y-x = d*(z-x)) : c = d*b := by
  linear_combination now - before

theorem rowCount (a b f q m : ℕ) (ha : a ≤ f*q^3) (hb : b ≤ f) :
    m*a + q^3*b ≤ (m+1)*(f*q^3) := by
  have h := Nat.add_le_add (Nat.mul_le_mul_left m ha) (Nat.mul_le_mul_left (q^3) hb)
  exact h.trans_eq (by ring)

/-- A pair split under two independent draws with probabilities
    between 1/4 and 3/4 has probability at most 5/8. -/
theorem pairSplit {a b : ℝ} (al : 1/4 ≤ a) (ah : a ≤ 3/4)
    (bl : 1/4 ≤ b) (bh : b ≤ 3/4) :
    a*(1-b) + b*(1-a) ≤ 5/8 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr al) (sub_nonneg.mpr bl),
    mul_nonneg (sub_nonneg.mpr ah) (sub_nonneg.mpr bh)]

/-- Deviation of a pair's mean overlap from half the layer size. -/
theorem overlap (a : ℝ) : a^2 + (1-a)^2 - 1/2 = 2*(a-1/2)^2 := by ring

theorem miss {x d t : ℝ} (low : x < d/2) (large : t ≤ d) (ht : 0 ≤ t) :
    t^2 ≤ 4*(x-d)^2 := by
  have h : t ≤ 2*(d-x) := by linarith
  nlinarith

/-- The small-density nodes contribute at most the threshold, even
    if all their row tests fail. The others pay the unweighted bad mass.
    D is the mass retained at the final level, averaged per node. -/
theorem weighted {I : Type*} (s : Finset I) (p D e : I → ℝ) (t : ℝ)
    (mass : ∑ i ∈ s, p i = 1)
    (hn : ∀ i ∈ s, 0 ≤ p i)
    (hd : ∀ i ∈ s, 0 ≤ D i ∧ D i ≤ 1)
    (he : ∀ i ∈ s, 0 ≤ e i ∧ e i ≤ 1) (ht : 0 ≤ t) :
    ∑ i ∈ s, p i * (D i * e i) ≤ t +
      ∑ i ∈ s, p i * (if D i < t then 0 else e i) := by
  calc
    _ ≤ ∑ i ∈ s, p i * (t + (if D i < t then 0 else e i)) := by
      apply Finset.sum_le_sum
      intro i hi
      apply mul_le_mul_of_nonneg_left _ (hn i hi)
      obtain ⟨d0,d1⟩ := hd i hi
      obtain ⟨e0,e1⟩ := he i hi
      split <;> nlinarith
    _ = _ := by simp only [mul_add, Finset.sum_add_distrib,
      ← Finset.sum_mul, mass, one_mul]

/-- Telescoping with terminal density weights. Bounds need only
    hold on paths with a positive surviving mass. -/
theorem weightedDrop {I : Type*} (s : Finset I) (p r r' e : I → ℝ)
    (price loss : ℝ)
    (hn : ∀ i ∈ s, 0 ≤ p i)
    (localDrop : ∀ i ∈ s, 0 < p i → price - loss * e i ≤ r i - r' i) :
    price * (∑ i ∈ s, p i) - loss * (∑ i ∈ s, p i*e i) ≤
      (∑ i ∈ s, p i*r i) - ∑ i ∈ s, p i*r' i := by
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib,
      ← Finset.sum_sub_distrib]
  apply Finset.sum_le_sum
  intro i hi
  rcases (hn i hi).eq_or_lt with h|h
  · rw [← h]; simp
  · have hh := mul_le_mul_of_nonneg_left (localDrop i hi h) h.le
    linarith

#print axioms noSelector
#print axioms oneSelector
#print axioms moreSelectors
#print axioms adjacent
#print axioms rowCount
#print axioms pairSplit
#print axioms overlap
#print axioms miss
#print axioms weighted
#print axioms weightedDrop
end SliceRecords
