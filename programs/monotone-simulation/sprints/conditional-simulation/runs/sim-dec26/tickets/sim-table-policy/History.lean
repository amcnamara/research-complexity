import Mathlib.Data.Finset.Card
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Policy
open Real
variable {E : Type} [DecidableEq E]
abbrev History := List (Bool × Bool)

/- The next address is entirely determined by the paired history.
   A terminal stage can be implemented by a dummy always-present address. -/
variable (address : History → E) (Y : Finset E)

def trace : ℕ → History × Finset E
  | 0 => ([], ∅)
  | n+1 =>
    let (h,b) := trace n
    let i := address h
    if i ∈ Y then ((true, false) :: h,b) else ((false, true) :: h, insert i b)

def restricted (T : Finset E) : ℕ → History
  | 0 => []
  | n+1 =>
    let h := restricted T n
    let i := address h
    (decide (i ∈ Y), decide (i ∈ T)) :: h

theorem agree (T : Finset E) (n : ℕ) (valid : Disjoint Y T)
    (paid : (trace address Y n).2 ⊆ T) :
    restricted address Y T n = (trace address Y n).1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [trace] at paid ⊢
    rw [restricted]
    cases he : trace address Y n with
    | mk h b =>
      rw [he] at paid ih
      by_cases hi : address h ∈ Y
      · have ht : address h ∉ T := Finset.disjoint_left.mp valid hi
        simp [hi] at paid
        have recH : restricted address Y T n = h := ih paid
        simp [recH, hi, ht]
      · simp only [hi, if_false] at paid
        have ht : address h ∈ T := paid (Finset.mem_insert_self _ _)
        have recH : restricted address Y T n = h :=
          ih (fun i hb => paid (Finset.mem_insert_of_mem hb))
        simp [recH, hi, ht]

/-- The counts just before negative answers, indexed from zero. Other
stages can only shrink the set. The initial bound may be exponential. -/
theorem decay (c : ℕ → ℝ) (d : ℝ) (V n : ℕ)
    (init : c 0 ≤ (2:ℝ)^V) (pos : ∀ i ≤ n, 1 ≤ c i)
    (step : ∀ i < n, c (i+1) ≤ (1-d)*c i) (hd : d < 1) :
    (n:ℝ)*d ≤ V * log 2 := by
  have aux (i : ℕ) (hi : i ≤ n) : log (c i) + (i:ℝ)*d ≤ V * log 2 := by
    induction i with
    | zero =>
      have h := log_le_log (by linarith [pos 0 (Nat.zero_le n)] : 0 < c 0) init
      simpa [log_pow] using h
    | succ i ih =>
      have hi' : i < n := hi
      have hc : 0 < c i := by linarith [pos i hi'.le]
      have hd' : 0 < 1-d := by linarith
      have h := log_le_log (by linarith [pos (i+1) hi] : 0 < c (i+1)) (step _ hi')
      rw [log_mul hd'.ne' hc.ne'] at h
      rw [Nat.cast_succ]
      linarith [log_le_sub_one_of_pos hd', ih hi'.le]
  linarith [aux n le_rfl, log_nonneg (pos n le_rfl)]

#print axioms agree
#print axioms decay
end Policy
