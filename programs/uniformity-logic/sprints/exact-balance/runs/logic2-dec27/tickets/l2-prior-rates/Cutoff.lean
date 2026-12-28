import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring

/-!
Arithmetic for the adjacent-length source comparison. The two hypotheses
on cnt are external statements about a single compiled table. They count
distinct accepted words, not paths. The clock recurrence counts complete
cycles after initialization, including one final transition in the base.
-/
namespace PriorRates

open Finset

def elapsed : ℕ → ℕ
  | 0 => 4
  | t+1 => elapsed t + 4 * 2^t

theorem cycles (t : ℕ) : elapsed t = 2^(t+2) := by
  induction t with
  | zero => decide
  | succ t ih =>
    rw [elapsed, ih]
    ring

def frame (K x f : ℕ) := 2*K + 2*x + f + 2

/-- Zero for an absent word length. No successful wrapper branch ends at zero. -/
def budget (K n j : ℕ) :=
  if 2*K + 2*j + 2 ≤ n then 2^(n-(2*K + 2*j + 2)) else 0

theorem enough (K f x j : ℕ) (h : j ≤ x) :
    2^f ≤ budget K (frame K x f) j := by
  unfold budget frame
  rw [if_pos (by omega)]
  exact Nat.pow_le_pow_right (by decide) (by omega)

theorem tooSmall (K f x j : ℕ) (h : x < j) :
    budget K (frame K x f) j ≤ 2^(f-2) := by
  unfold budget frame
  split
  · exact Nat.pow_le_pow_right (by decide) (by omega)
  · exact Nat.zero_le _

def total (K n : ℕ) (cnt : ℕ → ℕ → ℕ) :=
  ∑ j ∈ range (n+1), cnt j (budget K n j)

theorem frameSum (K f x : ℕ) (cnt : ℕ → ℕ → ℕ) (a : ℕ → ℕ)
    (stop : ∀ j t, t ≤ 2^(f-2) → cnt j t = 0)
    (settled : ∀ j, j ≤ x → ∀ t, 2^f ≤ t → cnt j t = a j) :
    total K (frame K x f) cnt = ∑ j ∈ range (x+1), a j := by
  unfold total
  calc
    _ = ∑ j ∈ range (x+1), cnt j (budget K (frame K x f) j) := by
      symm
      apply sum_subset
      · exact range_mono (by unfold frame; omega)
      · intro j _ hj
        apply stop
        exact tooSmall _ _ _ _ (by rw [mem_range] at hj; omega)
    _ = _ := by
      apply sum_congr rfl
      intro j hj
      have h : j ≤ x := by rw [mem_range] at hj; omega
      exact settled j h _ (enough _ _ _ _ h)

/-- For a positive target length r = x+1 the same table is used twice. -/
theorem adjacent (K f x : ℕ) (cnt : ℕ → ℕ → ℕ) (a : ℕ → ℕ)
    (stop : ∀ j t, t ≤ 2^(f-2) → cnt j t = 0)
    (settled : ∀ j, j ≤ x+1 → ∀ t, 2^f ≤ t → cnt j t = a j) :
    total K (frame K (x+1) f) cnt =
      total K (frame K x f) cnt + a (x+1) := by
  rw [frameSum K f (x+1) cnt a stop settled,
      frameSum K f x cnt a stop (fun j hj => settled j (by omega)),
      sum_range_succ]

#print axioms cycles
#print axioms enough
#print axioms tooSmall
#print axioms frameSum
#print axioms adjacent

end PriorRates
