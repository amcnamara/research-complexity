import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureBlocks

/-- A column from block s leaves every bit in that block free. A
    selector can reverse all three compared bits without losing the tie. -/
def count (s j gap bit : ℕ) : ℕ :=
  (if j > gap then 1 else 0) + (if s ≤ gap then 1 else 0) +
  (if j < s then 1 else if s < j then 0 else bit)

theorem block (s j gap bit : ℕ) (hb : bit ≤ 1) :
    (count s j gap bit = 1 ∨ count s j gap bit = 2) ∧
    (3 - count s j gap bit = 1 ∨ 3 - count s j gap bit = 2) := by
  unfold count
  split_ifs <;> omega

theorem moved (s j : ℕ) (hs : 0 < s) (hpos : 0 < j) (hj : j ≠ s) :
    ∃ l : ℕ, 0 < l ∧ l < max s j ∧
      (((if j > l then 1 else 0) + (if s ≤ l then 1 else 0) = 0) ∨
       ((if j > l then 1 else 0) + (if s ≤ l then 1 else 0) = 2)) := by
  by_cases h : j > s
  · refine ⟨s, hs, by omega, ?_⟩
    split_ifs <;> omega
  · refine ⟨j, hpos, by omega, ?_⟩
    split_ifs <;> omega

/-- An affine exchange difference has one coefficient at the pin and
    a common coefficient elsewhere. The no-pin test fixes the last value. -/
theorem exchange (r c p a : ℝ)
    (with_pin : c + p + (r-2)*a = 0)
    (without_pin : c + (r-1)*a = 0) : p = a := by
  linarith

/-- The dummy in a changed comparison makes either zero or three
    constant hits. Each case kills the constant term. -/
theorem dummy (c : ℝ) (rival : c = 0 ∨ c - 3*c + 3*c = 0) : c = 0 := by
  rcases rival with h | h <;> linarith

theorem single (c l : ℝ) (hc : c = 0)
    (rival : c - l = 0 ∨ c - 2*c - l + c + 2*l = 0) : l = 0 := by
  rcases rival with h | h <;> linarith

/-- z is the indicator that both free bits are zero. -/
theorem neither (x y : ℕ) (hx : x ≤ 1) (hy : y ≤ 1) :
    let z := if x + y = 0 then 1 else 0
    1 ≤ x+y+z ∧ x+y+z ≤ 2 ∧ x+z ≤ 1 ∧ y+z ≤ 1 := by
  dsimp
  split_ifs <;> omega

/-- For an exact quadratic in padded-mask membership, the pin with
    two mutually exclusive bits is tight. Only their pair remains. -/
theorem disjoint (c a b t : ℝ) (pin : c-c-a-b+a+b+t = 0) : t = 0 := by
  linarith

theorem pair (c a b z xy xz yz : ℝ)
    (hc : c = 0) (ha : a = 0) (hb : b = 0) (hz : z = 0)
    (hxz : xz = 0) (hyz : yz = 0)
    (tight : c-a-b-z+xy+xz+yz = 0) : xy = 0 := by
  linarith

/-- A strict gap survives a small move, also for a test losing at
    the endpoint. The common step can be picked from a finite list. -/
theorem strict_gap (gap change t : ℝ) (ht : 0 ≤ t)
    (small : t*(|change|+1) < gap) :
    0 < gap + t*change := by
  have lo := mul_le_mul_of_nonneg_left (neg_le_abs change) ht
  linarith

#print axioms block
#print axioms moved
#print axioms exchange
#print axioms dummy
#print axioms single
#print axioms neither
#print axioms disjoint
#print axioms pair
#print axioms strict_gap
end MixtureBlocks
