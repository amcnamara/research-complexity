import Std

/- If two synchronous scans of a common suffix are offset by a
   positive number of rows, successive checked updates form chains.
   All chains finish among the leftover rows. -/
namespace ResidualRows

variable {α : Type}

inductive Follows (step : α → α → Prop) (initial : α) : α → Prop
  | start : Follows step initial initial
  | update {x y : α} : Follows step initial x → step x y → Follows step initial y

theorem stride (step : α → α → Prop) (accept : α → Prop)
    (row : Nat → α) {j N : Nat} (positive : 0 < j) (inside : 0 < N)
    (paired : ∀ i, i+j < N → step (row i) (row (i+j)))
    (rest : ∀ i, i < N → N ≤ i+j → accept (row i)) :
    ∃ i, i < N ∧ Follows step (row 0) (row i) ∧ accept (row i) := by
  have walk (fuel i : Nat) (bound : N ≤ i+fuel) (index : i < N)
      (reachable : Follows step (row 0) (row i)) :
      ∃ k, k < N ∧ Follows step (row 0) (row k) ∧ accept (row k) := by
    induction fuel generalizing i with
    | zero => omega
    | succ n ih =>
      by_cases h : i+j < N
      · exact ih (i+j) (by omega) h (reachable.update (paired i h))
      · exact ⟨i, index, reachable, rest i index (by omega)⟩
  exact walk N 0 (by omega) inside .start

#print axioms stride

end ResidualRows
