import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Card

/-! Recover a winning set using only directions in the single prices.
The record-to-derivative premise can allow arbitrary free functions of pair prices. -/
namespace Offset

abbrev Word (n : ℕ) := Fin n → Bool

variable {n : ℕ}

def part (x y : Bool) : ℝ :=
  if y then (if x then 1 else -1) else 0

def probe (x y : Word n) : ℝ := ∑ i, part (x i) (y i)

theorem peaks (x y : Word n) (h : y ≠ x) : probe x y < probe x x := by
  have point : ∀ i, part (x i) (y i) ≤ part (x i) (x i) := by
    intro i
    cases x i <;> cases y i <;> simp [part]
  obtain ⟨i, hi⟩ := Function.ne_iff.mp h
  refine Finset.sum_lt_sum (fun j _ => point j) ⟨i, Finset.mem_univ _, ?_⟩
  cases hx : x i <;> cases hy : y i <;> simp [part, hx, hy] at *

/-- A probe result is a maximum if it bounds all winners and one attains it. -/
def reports (s : Set (Word n)) (d : Word n → ℝ) : Prop :=
  ∀ x, (∀ y ∈ s, probe x y ≤ d x) ∧ ∃ y ∈ s, probe x y = d x

theorem recover {s : Set (Word n)} {d : Word n → ℝ} (hd : reports s d)
    (x : Word n) : x ∈ s ↔ probe x x ≤ d x := by
  refine ⟨fun hx => (hd x).1 x hx, fun h => ?_⟩
  obtain ⟨y, hy, hit⟩ := (hd x).2
  by_cases he : y = x
  · exact he ▸ hy
  · exact (not_le_of_gt (peaks x y he) (h.trans (le_of_eq hit.symm))).elim

theorem count {T : Type*} [Fintype T] {r : ℕ}
    (win : T → Set (Word n)) (inj : Function.Injective win)
    (code : T → Fin r → Fin 3) (readout : (Fin r → Fin 3) → Word n → ℝ)
    (hd : ∀ t, reports (win t) (readout (code t))) : Fintype.card T ≤ 3^r := by
  have hc : Function.Injective code := by
    intro t u eq
    apply inj
    ext x
    rw [recover (hd t), recover (hd u), eq]
  simpa using Fintype.card_le_of_injective code hc

end Offset

#print axioms Offset.peaks
#print axioms Offset.recover
#print axioms Offset.count
