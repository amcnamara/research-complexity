import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

namespace OnlineTransfer

/-- Histories and answer paths are in reverse chronological order. -/
abbrev Policy (Q : Type) := List Q → Bool
abbrev Event (Z : Type) := Z → Bool
variable {Z Q : Type}

def answers (policy : Policy Q) : List Q → List Bool
  | [] => []
  | q :: h => policy (q :: h) :: answers policy h

def translate (f : Z → Policy Q) : List Q → List (Event Z)
  | [] => []
  | q :: h => (fun z => f z (q :: h)) :: translate f h

def lookup (z : Z) : Policy (Event Z)
  | [] => false
  | e :: _ => e z

theorem lengths (f : Z → Policy Q) (h : List Q) :
    (translate f h).length = h.length := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp [translate,ih]

theorem path (f : Z → Policy Q) (t : Policy (Event Z)) (h : List Q) :
    answers (fun l => t (translate f l)) h = answers t (translate f h) := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp [translate,answers,ih]

theorem ideal (f : Z → Policy Q) (z : Z) (h : List Q) :
    answers (lookup z) (translate f h) = answers (f z) h := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp [translate,answers,lookup,ih]

/-- One causal transformation handles every history, without looking
    at the next event. Marginal path equalities are assumed up to depth k. -/
theorem substitute {Y : Type} [Fintype Y] [Fintype Z]
    (A : Y → ℝ) (B : Z → ℝ) (t : Y → Policy (Event Z)) (k : ℕ)
    (ok : ∀ (e : List (Event Z)) (b : List Bool), e.length ≤ k →
      (∑ y, if answers (t y) e = b then A y else 0) =
        ∑ z, if answers (lookup z) e = b then B z else 0)
    (f : Z → Policy Q) (h : List Q) (b : List Bool) (hk : h.length ≤ k) :
    (∑ y, if answers (fun l => t y (translate f l)) h = b then A y else 0) =
      ∑ z, if answers (f z) h = b then B z else 0 := by
  have h' := ok (translate f h) b (by rwa [lengths])
  simpa only [path,ideal] using h'

/-- Sum the dedicated-row deficits and compare the global row. -/
theorem obstruction (pools total dedicated error mass : ℝ)
    (ded : pools - 2*pools*dedicated*error ≤ mass)
    (glob : mass ≤ pools - 1 + total*error) :
    1 ≤ (total + 2*pools*dedicated)*error := by linarith

#print axioms substitute
#print axioms obstruction
end OnlineTransfer
