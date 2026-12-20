import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Defs
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Perm
import Mathlib.Tactic.FinCases

namespace CornerMix

abbrev Pair := Bool × Bool
abbrev Choice := Fin 3
abbrev Perm := Equiv.Perm Choice

def good (z : Pair) : Prop := z ≠ (true, true)

def emit (z : Pair) (k : Choice) : Pair :=
  if k = 0 then z else if k = 1 then (!z.1, false) else (false, !z.2)

def act (z : Pair) : Perm :=
  if z.1 then Equiv.swap 0 1 else if z.2 then Equiv.swap 0 2 else Equiv.refl _

theorem local_action (z : Pair) (hz : good z) (k : Choice) :
    emit z k = emit (false, false) (act z k) := by
  rcases z with ⟨x, y⟩
  cases x <;> cases y <;> fin_cases k <;> simp [good, emit, act, Equiv.swap_apply_def] at *

variable {I : Type*}

def recode (z : I → Pair) : (I → Perm) ≃ (I → Perm) where
  toFun p i := (p i).trans (act (z i))
  invFun p i := (p i).trans (act (z i)).symm
  left_inv p := by funext i; ext k; simp
  right_inv p := by funext i; ext k; simp

def run (z : I → Pair) (p : I → Perm) (edit : Choice → I → Option Pair)
    (k : Choice) (i : I) : Pair :=
  (edit k i).getD (emit (z i) (p i k))

theorem equal_count [Fintype I] [DecidableEq I] (z : I → Pair) (hz : ∀ i, good (z i))
    (edit : Choice → I → Option Pair) (test : (Choice → I → Pair) → ℕ) :
    ∑ p : I → Perm, test (run z p edit) =
    ∑ p : I → Perm, test (run (fun _ => (false, false)) p edit) := by
  refine Fintype.sum_equiv (recode z) _ _ ?_
  intro p
  congr 1
  funext k i
  simp only [run, local_action _ (hz i)]
  rfl

theorem no_bad (z : I → Pair) (p : I → Perm) (edit : Choice → I → Option Pair)
    (valid : ∀ k i, good (run z p edit k i))
    (pinned : ∀ k i, edit k i ≠ none → good (z i)) :
    ∀ i, good (z i) := by
  intro i
  let k := (p i).symm 0
  by_cases h : edit k i = none
  · simpa [run, h, k, emit] using valid k i
  · exact pinned k i h

#print axioms local_action
#print axioms equal_count
#print axioms no_bad
end CornerMix
