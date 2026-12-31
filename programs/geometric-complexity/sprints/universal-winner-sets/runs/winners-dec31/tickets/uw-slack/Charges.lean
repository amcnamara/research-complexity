import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Entrywise accounting in the exact, restricted adverse test. -/
namespace SignedCharges
open Finset
variable {I : Type*} [Fintype I]

def dot (v x : I → ℝ) := ∑ i, v i * x i

/-- A wrong bit block can be charged, without subtracting
    any mass from the internal slack of that block. -/
theorem block (top chosen value gap debit : ℝ)
    (diff : top - chosen = 2 * gap)
    (inside : value ≤ chosen) (enough : debit ≤ 2 * gap) :
    0 ≤ chosen - value ∧ 0 ≤ 2 * gap - debit ∧
    top - value = (chosen - value) + (2 * gap - debit) + debit := by
  refine ⟨sub_nonneg.mpr inside, sub_nonneg.mpr enough, ?_⟩
  linarith

/-- If x agrees with a predicted slot, integrate its error into
    the corresponding discrepancy products. -/
theorem match_slot (e x y loss : I → ℝ) (c : ℝ)
    (row : dot e y ≤ c)
    (reserve : ∀ i, |e i * (y i - x i)| ≤ loss i) :
    0 ≤ c - dot e y ∧ (∀ i, 0 ≤ loss i + e i * (y i - x i)) ∧
    c - dot e x + ∑ i, loss i =
      (c - dot e y) + ∑ i, (loss i + e i * (y i - x i)) := by
  refine ⟨sub_nonneg.mpr row, fun i => ?_, ?_⟩
  · have b := (abs_le.mp (reserve i)).1
    linarith
  simp only [dot, Finset.sum_add_distrib, mul_sub, Finset.sum_sub_distrib]
  ring

/-- On the other column classes one unit of mask slack or discrepancy
    suffices. The remainder uses the constant and literal products. -/
theorem other_slot (e pos neg x : I → ℝ) (c m : ℝ)
    (split : ∀ i, e i = pos i - neg i)
    (hp : ∀ i, 0 ≤ pos i) (hn : ∀ i, 0 ≤ neg i)
    (lo : ∀ i, 0 ≤ x i) (hi : ∀ i, x i ≤ 1)
    (room : ∑ i, pos i ≤ m + c) :
    0 ≤ m + c - ∑ i, pos i ∧
    (∀ i, 0 ≤ pos i * (1 - x i) ∧ 0 ≤ neg i * x i) ∧
    m + c - dot e x = m + c - (∑ i, pos i) +
      ∑ i, (pos i * (1 - x i) + neg i * x i) := by
  refine ⟨sub_nonneg.mpr room, fun i => ⟨mul_nonneg (hp i) (sub_nonneg.mpr (hi i)),
    mul_nonneg (hn i) (lo i)⟩, ?_⟩
  have terms : ∀ i, pos i * (1 - x i) + neg i * x i = pos i - e i * x i := by
    intro i
    rw [split i]
    ring
  simp only [dot, terms, Finset.sum_sub_distrib]
  ring

/-- The aggregate identity for the prior one-hit pivot, with the
    oriented term carrying the entire false-positive reserve. -/
theorem pivot (t h p0 misses extra r : ℝ) :
    (1 - t)^2 + misses + r * extra =
      (1 - h) + (misses - p0 * t) + (t - 1) * (t - h) +
      (r * extra - t * (1 - p0 - h)) := by ring

/-- At large one-hit scale the moving cube still pays both reserves. -/
theorem moving (mu n r noise : ℝ) (hr : 1 ≤ r) (hrn : r ≤ n)
    (hm : 0 ≤ mu) (he : |noise| ≤ mu/2) :
    mu ≤ 2 * ((n + 1 - r) * mu + noise) ∧
    mu * r ≤ 2 * (r * mu - noise) := by
  obtain ⟨l, u⟩ := abs_le.mp he
  constructor
  · linarith [mul_le_mul_of_nonneg_right hrn hm]
  · linarith [mul_le_mul_of_nonneg_right hr hm]

/-- The pin moves the entire price into pairs. -/
theorem pinned (t : ℝ) : 1 - (t - t*(t-1)) = (1-t)^2 := by ring

#print axioms block
#print axioms match_slot
#print axioms other_slot
#print axioms pivot
#print axioms moving
#print axioms pinned
end SignedCharges

namespace SignedCharges
/-- Pair-only segment readings under a pin, including the outside case
    having the smallest absolute magnitude. -/
theorem incident (n s : ℝ) (sn : s ≤ n) (s3 : 3 ≤ s) :
    1 ≤ n * (2*s - 3) - s * (s-2) ∧
    -s * (s-2) ≤ -s ∧ -n*s - s * (s-2) ≤ -s := by
  have h := mul_nonneg (sub_nonneg.mpr sn) (show 0 ≤ 2*s - 3 by linarith)
  have h' := mul_nonneg (show 0 ≤ s by linarith) (show 0 ≤ s-3 by linarith)
  have h'' := mul_nonneg (show 0 ≤ n by linarith) (show 0 ≤ s by linarith)
  constructor
  · linarith
  constructor <;> linarith

/-- A single component shared by the two decomposed losses charges
    incompatible rows even when it is a strict mixture of endpoints. -/
theorem conflict (u v t L B d e : ℝ) (tp : 0 ≤ t) (tu : t ≤ 1)
    (hu : L ≤ u) (hv : L ≤ -v)
    (hd : u * (1-t) ≤ d) (he : (-v) * t ≤ e)
    (large : 2*B < L) : B < d ∨ B < e := by
  have a := mul_le_mul_of_nonneg_right hu (sub_nonneg.mpr tu)
  have b := mul_le_mul_of_nonneg_right hv tp
  by_contra! bad
  linarith [bad.1, bad.2]

/-- A nonnegative map still dominates the same mapped target. Under
    a new interpretation as a disjoint unit entry plus small residual,
    the target mass in the old decomposition must be small. -/
theorem relabel (G D K shift B : ℝ) (dom : K*G ≤ D)
    (same : D + G = 1 + shift) (budget : shift ≤ B) :
    (K+1)*G ≤ 1+B := by linarith

#print axioms incident
#print axioms conflict
#print axioms relabel
end SignedCharges

namespace SignedCharges
theorem correct_edge (xi xj a b : ℝ) :
    xi*xj - xi*a - xj*b + a*b = (xi-b)*(xj-a) := by ring

theorem flip (xi xj : ℝ) :
    (xi-1)*(xj-1) = (1-xi)*(1-xj) := by ring

theorem strict_loss (C raw fee : ℝ) (hc : 0 < C) (ht : raw ≤ C)
    (hf : fee ≤ 0) : C + 1 > raw + C * fee := by
  linarith [mul_nonpos_of_nonneg_of_nonpos hc.le hf]

#print axioms correct_edge
#print axioms flip
#print axioms strict_loss
end SignedCharges

namespace SignedCharges

/-- An approximate zero still forbids two heavy cells in one product
    when the opposite cross is controlled. -/
theorem cross (a b x y eta H u : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hu : 0 ≤ u) (one : u ≤ a*x) (two : u ≤ b*y)
    (hit : a*y ≤ eta) (other : b*x ≤ H) (tiny : eta*H < u*u) : False := by
  have p := mul_le_mul one two hu (mul_nonneg ha hx)
  have q := mul_le_mul hit other (mul_nonneg hb hx) ((mul_nonneg ha hy).trans hit)
  have r : a*x*(b*y) = a*y*(b*x) := by ring
  exact (not_le.mpr tiny) (p.trans (le_trans (le_of_eq r) q))

#print axioms cross
end SignedCharges
