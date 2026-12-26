import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Ring.Pow
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RegularPyramid
open Finset

-- Coordinates grow by zero or one per unit of time.
def wait (a b len t : ℕ) := max a (b + t - len)
def rush (a b t : ℕ) := min (a + t) b

theorem moves (a b len t : ℕ) :
    (wait a b len (t+1) = wait a b len t ∨
     wait a b len (t+1) = wait a b len t + 1) ∧
    (rush a b (t+1) = rush a b t ∨ rush a b (t+1) = rush a b t + 1) := by
  unfold wait rush
  omega

theorem ends {a b c len : ℕ} (lo : a < b) (mid : b < c) (hi : c < a + len) :
    wait a b len 0 = a ∧ rush a c 0 = a ∧
    wait a b len 1 = a ∧ rush a c 1 = a+1 ∧
    wait a b len len = b ∧ rush a c len = c := by
  unfold wait rush
  omega

def loc (K d i u : ℕ) := d*K + 2*i*K + u

theorem reach {K d i u v w : ℕ} (h : u < K) (j : v < K) (l : w < K) :
    loc K d i u < loc K (d+1) i v ∧
    loc K (d+1) i v < loc K (d+1) (i+1) w ∧
    loc K (d+1) (i+1) w < loc K d i u + 4*K := by
  unfold loc
  simp only [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
  omega

theorem separated {K d i u v : ℕ} (h : u < K) :
    loc K (d+1) (i+1) u < loc K d (i+2) v := by
  unfold loc
  simp only [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
  omega

-- At time t>0 siblings differ. Same-type paths from two parents are ordered.
-- Cross-type paths two or more parents apart cannot meet either.
theorem sibling {a b c len t : ℕ} (lo : a < b) (mid : b < c)
    (hi : c < a + len) (ht : 0 < t) (hl : t ≤ len) :
    wait a b len t < rush a c t := by
  unfold wait rush
  omega

theorem parallel {a b f g len t : ℕ} (parents : a < f) (children : b < g) :
    wait a b len t < wait f g len t ∧ rush a b t < rush f g t := by
  unfold wait rush
  omega

theorem across {a b f g len t : ℕ} (h : b < f) :
    rush a b t < wait f g len t := by
  unfold wait rush
  omega

-- For independent uniform offsets the marked factor is 27 on a hit, 1 otherwise.
theorem hitFactor {V : Type*} (seeds : Finset V) (K : ℝ) (hK : 0 < K)
    (count : V → ℕ) (hit : V → ℝ)
    (bound : ∀ i ∈ seeds, 0 ≤ hit i ∧ hit i ≤ (count i : ℝ) / K) :
    ∏ i ∈ seeds, (1+26*hit i) ≤ (1+26/K)^(∑ i ∈ seeds, count i) := by
  rw [← Finset.prod_pow_eq_pow_sum]
  apply prod_le_prod
  · intro i h
    linarith [(bound i h).1]
  · intro i h
    have p := (bound i h).2
    have z : 0 ≤ 26 / K := div_nonneg (by norm_num) hK.le
    have b := one_add_mul_le_pow (show (-2:ℝ) ≤ 26/K by linarith) (count i)
    calc
      _ ≤ 1 + (count i : ℝ) * (26/K) := by
        rw [← mul_div_assoc, mul_comm (count i : ℝ), mul_div_assoc]
        linarith
      _ ≤ _ := by linarith

#print axioms moves
#print axioms ends
#print axioms reach
#print axioms separated
#print axioms sibling
#print axioms parallel
#print axioms across
#print axioms hitFactor
end RegularPyramid
