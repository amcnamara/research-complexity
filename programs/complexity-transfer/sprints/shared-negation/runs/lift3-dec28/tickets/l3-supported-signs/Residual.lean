
import Mathlib.Data.Nat.Basic
import Mathlib.Order.Basic

namespace Residual

/-- A shared window guard. The count of exceptional sites can overshoot
    the stated budget only where the relaxed calculation is still exact. -/
theorem guard (a w weight bad : ℕ) (low : a ≤ weight)
    (high : weight < a + w) :
    (bad ≤ w → weight + bad < a + 2*w) ∧
    (weight + bad < a + 2*w → bad < 2*w) := by omega

/-- Changing all ports at one site one at a time pays for any fall of
    the exceptional indicator, which has only two values. -/
theorem localScore (x y i j : ℕ) (step : x < y) (unit : i ≤ 1) :
    x+i ≤ y+j := by omega

/-- The tables okL and okR encode which bits the individual ends allow.
    Sensitive ends retain the original bit. Other ends can reassemble
    their choices independently while preserving their parity label. -/
theorem repairEdge (left right : Bool) (fixedL fixedR : Prop)
    (okL okR : Bool → Prop) (canL : okL left ∧ okR left)
    (canR : okL right ∧ okR right)
    (agree : fixedL → fixedR → left = right) :
    ∃ t, okL t ∧ okR t ∧ (fixedL → t = left) ∧ (fixedR → t = right) := by
  classical
  by_cases h : fixedL
  · exact ⟨left, canL.1, canL.2, fun _ => rfl, agree h⟩
  · exact ⟨right, canR.1, canR.2, fun e => (h e).elim, fun _ => rfl⟩

variable {E V : Type}

/-- Assemble a global choice preserving the entire vector of local
    contributions, with incident constraints already expanded over edges. -/
theorem glue (l r : E → V) (a b : E → Bool) (sensitive : V → Prop)
    (left right : E → Bool → Prop) (allowed : V → (E → Bool) → Bool → Prop)
    (charge : V → Bool)
    (cover : ∀ e, left e (a e) ∧ right e (a e) ∧ left e (b e) ∧ right e (b e))
    (exactPair : ∀ e, sensitive (l e) → sensitive (r e) → a e = b e)
    (localRule : ∀ v t,
      (∀ e, l e = v → left e (t e) ∧ (sensitive v → t e = a e)) →
      (∀ e, r e = v → right e (t e) ∧ (sensitive v → t e = b e)) →
      allowed v t (charge v)) :
    ∃ t, ∀ v, allowed v t (charge v) := by
  have per : ∀ e, ∃ t, left e t ∧ right e t ∧
      (sensitive (l e) → t = a e) ∧ (sensitive (r e) → t = b e) := by
    intro e
    obtain ⟨h₁,h₂,h₃,h₄⟩ := cover e
    exact repairEdge _ _ _ _ _ _ ⟨h₁,h₂⟩ ⟨h₃,h₄⟩ (exactPair e)
  let t := fun e => Classical.choose (per e)
  have ht := fun e => Classical.choose_spec (per e)
  refine ⟨t, fun v => localRule v t ?_ ?_⟩
  · intro e eq
    subst v
    exact ⟨(ht e).1,(ht e).2.2.1⟩
  · intro e eq
    subst v
    exact ⟨(ht e).2.1,(ht e).2.2.2⟩

/-- Equal outer transcripts force agreement on every reached prefix.
    Each entry denotes a NOT input, not its complement. -/
theorem between (n : ℕ) (a b c : ℕ → Prop)
    (eq : ∀ i < n, a i ↔ c i)
    (atPrefix : ∀ i < n, (∀ j < i, a j ↔ b j) →
      (a i → b i) ∧ (b i → c i)) :
    ∀ i < n, a i ↔ b i := by
  intro i
  induction i using Nat.strong_induction_on with
  | h i ih =>
    intro hi
    obtain ⟨ab,bc⟩ := atPrefix i hi (fun j hj => ih j hj (Nat.lt_trans hj hi))
    exact ⟨ab,fun hb => (eq i hi).mpr (bc hb)⟩

theorem full (fm fp g : Prop) (covers : fp) (residual : ¬fm → fp → g) :
    fm ∨ (fp ∧ g) := by
  classical
  by_cases h : fm
  · exact .inl h
  · exact .inr ⟨covers, residual h covers⟩

#print axioms guard
#print axioms localScore
#print axioms repairEdge
#print axioms glue
#print axioms between
#print axioms full
end Residual
