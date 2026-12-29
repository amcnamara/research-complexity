import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace Observations
open Finset

/-! A hit list can be extended by simultaneous matches. Without a jump
each hit has a predecessor within one in the list *before* the query. -/
theorem filledPrefix (hit : ℕ → ℕ → Prop)
    (start : ∀ i, hit 0 i → i = 0)
    (keep : ∀ t i, hit t i → hit (t+1) i)
    (step : ∀ t i, hit (t+1) i → ∃ k, hit t k ∧ i ≤ k+1)
    (t i : ℕ) (hi : hit t i) : i ≤ t ∧ ∀ j ≤ i, hit t j := by
  induction t generalizing i with
  | zero =>
    have := start i hi
    exact ⟨by omega, fun j hj => by rwa [show j = i by omega]⟩
  | succ t ih =>
    obtain ⟨k, hk, h⟩ := step t i hi
    obtain ⟨kt, all⟩ := ih k hk
    refine ⟨by omega, ?_⟩
    intro j hj
    by_cases e : j = i
    · exact e.symm ▸ hi
    · exact keep t j (all j (by omega))

/-- The number of occurrences discarded by dropping *all* repeated
groups is at most twice the number of repeat openings. -/
theorem repeats {α : Type} (indices : Finset α) (count : α → ℕ) :
    (∑ i ∈ indices, if 2 ≤ count i then count i else 0)
        ≤ 2 * ∑ i ∈ indices, (count i - 1) := by
  rw [mul_sum]
  apply sum_le_sum
  intro i _
  split <;> omega

theorem many_complete (m s r h p f : ℕ)
    (large : 16*(1+2*s) ≤ m)
    (rep : 16*r ≤ m) (read : 16*h ≤ m) (jump : 16*p ≤ m)
    (stop : m ≤ 1+2*s+2*r+h+p+f) :
    m ≤ 2*f := by omega

/-- Integer masses with a common denominator M. For each site and
word separately, stopping may lose at most e units of accepting mass. -/
theorem coverage {Z W : Type} (sites : Finset Z) (words : Finset W)
    (accept hit : Z → W → ℕ) (M H e : ℕ) (positive : 0 < M)
    (complete : ∀ z ∈ sites, M ≤ ∑ w ∈ words, accept z w)
    (bound : ∀ z ∈ sites, ∀ w ∈ words, accept z w ≤ 4 * hit z w + e)
    (cost : ∀ w ∈ words, ∑ z ∈ sites, hit z w ≤ H*M)
    (small : sites.card*e ≤ M) :
    sites.card ≤ words.card*(4*H+1) := by
  have each (w : W) (hw : w ∈ words) :
      ∑ z ∈ sites, accept z w ≤ (4*H+1)*M := calc
    _ ≤ ∑ z ∈ sites, (4*hit z w + e) := sum_le_sum fun z hz => bound z hz w hw
    _ = 4 * ∑ z ∈ sites, hit z w + sites.card*e := by
        rw [sum_add_distrib, ← mul_sum]; simp
    _ ≤ 4*(H*M)+M := Nat.add_le_add (Nat.mul_le_mul_left _ (cost w hw)) small
    _ = _ := by ring
  apply Nat.le_of_mul_le_mul_right _ positive
  calc
    _ = ∑ _z ∈ sites, M := by simp
    _ ≤ ∑ z ∈ sites, ∑ w ∈ words, accept z w := sum_le_sum complete
    _ = ∑ w ∈ words, ∑ z ∈ sites, accept z w := sum_comm
    _ ≤ ∑ _w ∈ words, (4*H+1)*M := sum_le_sum each
    _ = _ := by simp; ring

/-- The transformed radius is 2^19 times m^2 times n^(67/4) times r. -/
theorem scale (m r V W : ℕ) (pos : 1 ≤ m)
    (count : r^2 ≤ W*(16*(4*m)*(2*(4*m)+1)^2+1)) :
    (2^19*m^2*V*r)^2 ≤ 2^51*m^7*V^2*W := by
  have h : (2*(4*m)+1)^2 ≤ (9*m)^2 := Nat.pow_le_pow_left (by omega) _
  have z : 1 ≤ m^3 := Nat.one_le_pow 3 m pos
  have k : 16*(4*m)*(2*(4*m)+1)^2+1 ≤ 2^13*m^3 := calc
    _ ≤ 16*(4*m)*(9*m)^2+1 := Nat.add_le_add_right (Nat.mul_le_mul_left _ h) _
    _ = 5184*m^3+1 := by ring
    _ ≤ _ := by omega
  calc
    _ = (2^19*m^2*V)^2 * r^2 := by ring
    _ ≤ (2^19*m^2*V)^2 * (W*(2^13*m^3)) :=
        Nat.mul_le_mul_left _ (count.trans (Nat.mul_le_mul_left _ k))
    _ = _ := by ring

#print axioms filledPrefix
#print axioms repeats
#print axioms many_complete
#print axioms coverage
#print axioms scale
end Observations
