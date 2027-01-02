import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SuffixContext
open Finset

/-- Triangular rows selected by placing their diagonal before all other
points in their support admit no nontrivial linear relation. -/
theorem triangular (s : Finset ℕ) (A : ℕ → ℕ → ℝ)
    (diag : ∀ i ∈ s, A i i ≠ 0) (early : ∀ i ∈ s, ∀ j ∈ s, j < i → A i j = 0)
    (c : ℕ → ℝ) (rel : ∀ j ∈ s, ∑ i ∈ s, c i * A i j = 0) :
    ∀ i ∈ s, c i = 0 := by
  intro k hk
  by_contra nonzero
  let t := s.filter fun i => c i ≠ 0
  have h : t.Nonempty := ⟨k, mem_filter.mpr ⟨hk, nonzero⟩⟩
  let j := t.min' h
  have hj : j ∈ t := min'_mem _ _
  obtain ⟨hs, hc⟩ := mem_filter.mp hj
  have eq := rel j hs
  rw [sum_eq_single_of_mem j hs] at eq
  · exact mul_ne_zero hc (diag j hs) eq
  · intro i hi hij
    by_cases z : c i = 0
    · rw [z,zero_mul]
    have ji : j ≤ i := min'_le _ _ (mem_filter.mpr ⟨hi,z⟩)
    rw [early i hi j hs (lt_of_le_of_ne ji (Ne.symm hij)),mul_zero]

/-- Iterate the deficit bound for samples drawn without replacement. -/
theorem deficit (D : ℕ → ℝ) (d a : ℝ) (ha : 0 ≤ a)
    (initial : D 0 ≤ d) (k : ℕ)
    (step : ∀ j < k, D (j+1) ≤ a*D j) : D k ≤ d*a^k := by
  induction k with
  | zero => simpa using initial
  | succ k ih =>
    calc
      D (k+1) ≤ a*D k := step k (Nat.lt_succ_self k)
      _ ≤ a*(d*a^k) := mul_le_mul_of_nonneg_left (ih (fun j hj =>
        step j (Nat.lt_succ_of_lt hj))) ha
      _ = d*a^(k+1) := by rw [pow_succ]; ring

/-- A linear combination of error tables vanishing on an entry still
vanishes there, even with signed coefficients. -/
theorem forced {I : Type*} (s : Finset I) (a v : I → ℝ) (x : ℝ)
    (hx : x = ∑ i ∈ s, a i*v i) (zero : ∀ i ∈ s, v i = 0) : x = 0 := by
  rw [hx]
  exact sum_eq_zero fun i hi => by rw [zero i hi,mul_zero]

/-- Split the shift between a batch mismatch and the context bits.
The case of two agreements is allowed only as a completion. -/
theorem paired (h h' e : ℝ) (diff tag : Bool) :
    let a : ℝ := if diff then 1 else 0
    let b : ℝ := if tag then 1 else 0
    (h - e*a) + (h' - e*b*(1-a)) = h+h'-e+e*(1-a)*(1-b) := by
  cases diff <;> cases tag <;> simp <;> ring

#print axioms triangular
#print axioms deficit
#print axioms forced
#print axioms paired
end SuffixContext
