import Mathlib.Data.Set.Lattice
import Mathlib.Data.Nat.Basic

namespace Hidden
variable {X : Type}

/-- A positive deletion round retains every entry of every true
witness. This works on all words satisfying the earlier guards. -/
theorem survive {step : Set X → Set X} {row : Set X}
    (safe : ∀ A, row ⊆ A → row ⊆ step A) (A : Set X) (h : row ⊆ A) :
    ∀ t : ℕ, row ⊆ step^[t] A := by
  intro t
  induction t with
  | zero => exact h
  | succ t ih => rw [Function.iterate_succ_apply']; exact safe _ ih

/-- Temporarily fixing one entry is still a positive gate substitution. -/
def trial (step : Set X → Set X) (good : Set X → Prop)
    (masks : X → Set X) (A : Set X) := {x | x ∈ A ∧ good (step (A ∩ masks x))}

theorem positive {step : Set X → Set X} (inc : Monotone step)
    {good : Set X → Prop} (up : ∀ A B, A ⊆ B → good A → good B)
    (masks : X → Set X) : Monotone (trial step good masks) := by
  intro A B le x hx
  refine ⟨le hx.1, up _ _ (inc ?_) hx.2⟩
  exact fun _ ha => ⟨le ha.1,ha.2⟩

theorem preserve {step : Set X → Set X} {good : Set X → Prop} {row : Set X}
    (safe : ∀ A, row ⊆ A → good (step A))
    (masks : X → Set X) (ok : ∀ x ∈ row, row ⊆ masks x)
    (A : Set X) (has : row ⊆ A) : row ⊆ trial step good masks A := by
  intro x hx
  exact ⟨has hx, safe _ (fun _ h => ⟨has h, ok _ hx h⟩)⟩

/-- A possible value at any bit isolated by the check equals
the true value as soon as the remaining parity is fixed. -/
theorem isolated (v t desired rest : Bool)
    (actual : (t ^^ rest) = desired) (ok : (v ^^ rest) = desired) :
    v = t := by
  cases v <;> cases t <;> cases rest <;> simp_all

/-- In a forest obtained by deleting one guessed site, the actual
ordered deductions force at most one completion in each branch.
A second independent assignment is impossible by the final check. -/
theorem distinctBranch {I : Type} (s : I → X) (i : I)
    (on : I → Prop) (forced : ∀ j, on j → s j = s i)
    (j : I) (ne : s j ≠ s i) : ¬on j := fun h => ne (forced j h)

#print axioms survive
#print axioms positive
#print axioms preserve
#print axioms isolated
#print axioms distinctBranch
end Hidden
