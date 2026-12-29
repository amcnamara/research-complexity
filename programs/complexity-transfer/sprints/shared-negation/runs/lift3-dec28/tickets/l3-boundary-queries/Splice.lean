import Mathlib.Data.Nat.Basic

namespace Splice

/-- Source -> consumer comparisons along all wires of a topological DAG.
Truth at the source's reference must suffice for the consumer's demand. -/
theorem dominates (given need cut : ℕ → Prop)
    (wire : ∀ i, need i → given i)
    (gate : ∀ i, (∀ j, j < i → need j → cut j) → given i → cut i) :
    ∀ i, given i → cut i := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih => exact gate i (fun j lt n => ih j lt (wire j n))

def value : List Bool → ℕ
  | [] => 0
  | b :: tail => (if b then 2^tail.length else 0) + value tail

theorem limit (x : List Bool) : value x < 2^x.length := by
  induction x with
  | nil => simp [value]
  | cons b x ih =>
    cases b <;> simp only [value, List.length_cons, Nat.pow_succ, ↓reduceIte]
    all_goals
      simp at *
      omega

/-- The first unmatched producer after a tied prefix has to rise.
On equality the physical answer would agree with the cut answer. -/
theorem strict {p t : List Bool} (size : p.length = t.length) (ne : p ≠ t)
    (step : ∀ i : ℕ, i < p.length →
       (∀ j : ℕ, j < i → p[j]? = t[j]?) →
       p[i]? = some true → t[i]? = some true) :
    value p < value t := by
  induction p generalizing t with
  | nil =>
    cases t <;> simp_all
  | cons x p ih =>
    cases t with
    | nil => simp at size
    | cons y t =>
      have eq : p.length = t.length := by simpa using size
      by_cases h : x = y
      · subst y
        have f : p ≠ t := fun e => ne (by rw [e])
        have tail : ∀ i : ℕ, i < p.length →
            (∀ j : ℕ, j < i → p[j]? = t[j]?) →
            p[i]? = some true → t[i]? = some true := by
          intro i le agree high
          apply step (i+1) (by simpa using le) _ high
          intro j lt
          cases j with
          | zero => rfl
          | succ j => exact agree j (by omega)
        have r := ih eq f tail
        simp only [value, eq]
        exact Nat.add_lt_add_left r _
      · have head := step 0 (by simp) (by simp)
        have ord : x = false ∧ y = true := by
          cases x <;> cases y <;> simp at head h ⊢
        have bound := limit p
        rw [eq] at bound
        simp [value, ord.1, ord.2]
        omega

theorem opposite {a₀ a₁ b₀ b₁ t : ℕ} (rise : a₁+b₀ < t)
    (first : t ≤ a₀+b₀) (second : t ≤ a₁+b₁) :
    a₁ < a₀ ∧ b₀ < b₁ := by omega

#print axioms dominates
#print axioms limit
#print axioms strict
#print axioms opposite

end Splice
