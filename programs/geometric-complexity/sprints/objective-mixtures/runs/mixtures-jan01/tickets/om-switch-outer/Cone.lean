import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace SwitchCone
open Finset

/-- A first nonzero integer on a word cannot be negative if a small
    error brings its representative into the cone of sound signs. -/
theorem first (x : ℤ) (value err : ℝ)
    (h : value = x + err) (ok : 0 ≤ value) (small : err < 1) :
    0 ≤ x := by
  by_contra! hn
  have hx : (x : ℝ) + 1 ≤ 0 := by exact_mod_cast (Int.add_one_le_of_lt hn)
  linarith

/-- Elementary gate link at a binary endpoint, including the upper cap. -/
theorem gate (x t M u : ℝ) (hb : x = 0 ∨ x = 1)
    (ha : 0 ≤ u) (ht : u ≤ t) (hl : t-M*(1-x) ≤ u) (hu : u ≤ M*x) :
    u = t*x := by
  rcases hb with h|h
  · rw [h, mul_zero] at hu ⊢
    exact le_antisymm hu ha
  · rw [h, sub_self, mul_zero, sub_zero] at hl
    rw [h, mul_one]
    exact le_antisymm ht hl

/-- The split is unique at a binary input. This scalar argument also
    works when both sides of a disjunction have internal fibers. -/
theorem fixed (x p a b : ℝ)
    (hx : x = 0 ∨ x = 1) (hp : 0 < p) (hu : p ≤ 1)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (ha' : a ≤ 1) (hb' : b ≤ 1)
    (he : x = p*a+(1-p)*b) : a = x := by
  rcases hx with h|h
  · rw [h] at he ⊢
    have z := mul_nonneg (sub_nonneg.mpr hu) hb
    by_contra h'
    linarith [mul_pos hp (ha.lt_of_ne (Ne.symm h'))]
  · rw [h] at he ⊢
    have z := mul_le_mul_of_nonneg_left hb' (sub_nonneg.mpr hu)
    by_contra h'
    linarith [mul_lt_mul_of_pos_left (ha'.lt_of_ne h') hp]

/-- Scalar probability bound for a restricted event: if a dense part
    misses, the rare singleton counts, otherwise there is no positive
    singleton demand from that event. -/
theorem demand (j m : ℕ) :
    (m : ℝ)*(1-j) ≤ if j = 0 then (m : ℝ) else 0 := by
  split
  · rename_i h
    simp [h]
  · rename_i h
    have a : 1 ≤ (j : ℝ) := by exact_mod_cast (Nat.one_le_iff_ne_zero.mpr h)
    exact mul_nonpos_of_nonneg_of_nonpos (Nat.cast_nonneg m) (sub_nonpos.mpr a)

/-- Every selected small dense part plus an arbitrary rare part has
    nonnegative loss, assuming the three projected budget inequalities. -/
theorem rare {h : ℕ} (f d w : ℝ) (p m : Fin h → ℝ)
    (hp : ∀ i, 0 ≤ p i)
    (hg : ∀ i, 0 ≤ 1 - m i + m i*(m i-1)/2)
    (mass : ∑ i, p i ≤ f)
    (ones : d ≤ ∑ i, p i*m i)
    (pairs : ∑ i, p i*(m i*(m i-1)/2) ≤ w) :
    0 ≤ f-d+w := by
  have H : 0 ≤ ∑ i, p i*(1 - m i + m i*(m i-1)/2) :=
    sum_nonneg fun i _ => mul_nonneg (hp i) (hg i)
  simp only [mul_add, mul_sub, mul_one, sum_add_distrib, sum_sub_distrib] at H pairs
  linarith

/-- Averaging the dense inequalities over small subparts. -/
theorem dense (m n p w : ℝ) (hm : 1 < m) (hn : m ≤ n) (hp : 0 ≤ p)
    (h : (n-1)*p ≤ (m-1)*w) : p ≤ w := by
  have t := mul_le_mul_of_nonneg_right hn hp
  apply le_of_mul_le_mul_left _ (sub_pos.mpr hm)
  linarith

#print axioms first
#print axioms gate
#print axioms fixed
#print axioms demand
#print axioms rare
#print axioms dense
end SwitchCone
