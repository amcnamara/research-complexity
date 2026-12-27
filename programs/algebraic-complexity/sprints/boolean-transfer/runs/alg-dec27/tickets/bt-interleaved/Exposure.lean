import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Data.Finset.Union

namespace Interleaved.Exposure
open Finset
variable {E V : Type*} [DecidableEq E] [DecidableEq V]

theorem union_cap {α β : Type*} [DecidableEq β] (s : Finset α)
    (f : α → Finset β) (b : ℕ) (cap : ∀ a, (f a).card ≤ b) :
    (s.biUnion f).card ≤ b * s.card := by
  calc
    _ ≤ ∑ a ∈ s, (f a).card := card_biUnion_le
    _ ≤ ∑ _a ∈ s, b := sum_le_sum fun a _ => cap a
    _ = _ := by rw [sum_const, nsmul_eq_mul, Nat.cast_id, Nat.mul_comm]

/-- Each active site that appeared is on a marked edge first touched
at some trial. Each trial touches at most eight edges of two ends. -/
theorem active_cap (N : E → Finset E) (ends : E → Finset V)
    (trials : Finset E) (active : Finset V) (b : ℕ)
    (degree : ∀ e, (N e).card ≤ 8) (two : ∀ e, (ends e).card ≤ 2)
    (budget : trials.card ≤ b)
    (cover : ∀ v ∈ active, ∃ t ∈ trials, ∃ e ∈ N t, v ∈ ends e) :
    active.card ≤ 16 * b := by
  have h : active ⊆ (trials.biUnion N).biUnion ends := by
    intro v hv
    obtain ⟨t, ht, e, he, hve⟩ := cover v hv
    exact mem_biUnion.mpr ⟨e, mem_biUnion.mpr ⟨t, ht, he⟩, hve⟩
  have h₁ := card_le_card h
  have h₂ := union_cap (trials.biUnion N) ends 2 two
  have h₃ := union_cap trials N 8 degree
  omega

/-- Ignore early completions. In state A, trial edges are uniform
on the union of closed incidence neighborhoods of A. A hit in A
ends the experiment. Otherwise discard all touched edges from A.
With an empty frontier the chance of another trial is zero. -/
def misses (N : E → Finset E) : ℕ → Finset E → ℚ
  | 0, _ => 1
  | k+1, A =>
      let C := A.biUnion N
      (∑ e ∈ C \ A, misses N k (A \ N e)) / (C.card : ℚ)

theorem tail (N : E → Finset E) (self : ∀ e, e ∈ N e)
    (degree : ∀ e, (N e).card ≤ 8) (k : ℕ) (A : Finset E) :
    misses N k A ≤ (7/8 : ℚ)^k := by
  induction k generalizing A with
  | zero => simp [misses]
  | succ k ih =>
    let C := A.biUnion N
    change (∑ e ∈ C \ A, misses N k (A \ N e)) / (C.card : ℚ) ≤ _
    have sub : A ⊆ C := fun e he => mem_biUnion.mpr ⟨e, he, self e⟩
    by_cases hz : C.card = 0
    · rw [hz, Nat.cast_zero, div_zero]
      positivity
    have hpos : 0 < (C.card : ℚ) := Nat.cast_pos.mpr (Nat.pos_of_ne_zero hz)
    have cnt : 8 * (C \ A).card ≤ 7 * C.card := by
      have hcard := card_sdiff_add_card_eq_card sub
      have hc : C.card ≤ 8 * A.card := union_cap A N 8 degree
      omega
    have frac : (↑(C \ A).card : ℚ) ≤ (7/8) * C.card := by
      have hc := Nat.cast_le (α := ℚ) |>.mpr cnt
      rw [Nat.cast_mul, Nat.cast_mul, Nat.cast_ofNat, Nat.cast_ofNat] at hc
      linarith
    apply (div_le_iff₀ hpos).mpr
    calc
      _ ≤ ∑ _e ∈ C \ A, (7/8 : ℚ)^k := sum_le_sum fun e _ => ih (A \ N e)
      _ = (↑(C \ A).card : ℚ) * (7/8)^k := by rw [sum_const, nsmul_eq_mul]
      _ ≤ (7/8 * (C.card : ℚ)) * (7/8)^k :=
        mul_le_mul_of_nonneg_right frac (by positivity)
      _ = _ := by
        rw [pow_succ]
        ring

#print axioms active_cap
#print axioms tail

end Interleaved.Exposure
