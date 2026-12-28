import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Bool.Basic

/-!
A single sign of error is propagated through a monotone binary operation.
Finite test labels may represent distinct choices producing the same input.
The union is indexed by the paid physical nodes, regardless of reuse.
-/

namespace RankShared

def miss (sign actual approx : Bool) : Prop := actual = sign ∧ approx ≠ sign

lemma orderTrue (a b : Bool) (h : ¬ miss true a b) : a ≤ b := by
  cases a <;> cases b <;> simp_all [miss]

lemma orderFalse (a b : Bool) (h : ¬ miss false a b) : b ≤ a := by
  cases a <;> cases b <;> simp_all [miss]

theorem gate (op : Bool → Bool → Bool)
    (mono : ∀ a b c d, a ≤ c → b ≤ d → op a b ≤ op c d)
    (s a b u v out : Bool) (bad : miss s (op a b) out) :
    miss s (op u v) out ∨ miss s a u ∨ miss s b v := by
  by_cases left : miss s a u
  · exact Or.inr (Or.inl left)
  by_cases right : miss s b v
  · exact Or.inr (Or.inr right)
  refine Or.inl ⟨?_, bad.2⟩
  cases s
  · have h := mono u v a b (orderFalse a u left) (orderFalse b v right)
    rw [bad.1] at h
    cases e : op u v
    · rfl
    · rw [e] at h
      exact absurd h (by decide)
  · have h := mono a b u v (orderTrue a u left) (orderTrue b v right)
    rw [bad.1] at h
    cases e : op u v
    · rw [e] at h
      exact absurd h (by decide)
    · rfl

theorem charge {V X : Type} [DecidableEq X] (level : V → ℕ)
    (paid : Finset V) (failure localError : V → Finset X)
    (step : ∀ v x, x ∈ failure v →
      (v ∈ paid ∧ x ∈ localError v) ∨ ∃ u, level u < level v ∧ x ∈ failure u)
    (limit : ℕ) (cap : ∀ v ∈ paid, (localError v).card ≤ limit)
    (root : V) : (failure root).card ≤ paid.card * limit := by
  have lift (n : ℕ) (v : V) (lt : level v < n) :
      failure v ⊆ paid.biUnion localError := by
    induction n generalizing v with
    | zero => omega
    | succ n ih =>
      intro x hx
      rcases step v x hx with h | ⟨u, hu, h⟩
      · exact Finset.mem_biUnion.mpr ⟨v, h.1, h.2⟩
      · exact ih u (by omega) h
  exact (Finset.card_le_card (lift _ root (Nat.lt_succ_self _))).trans
    (Finset.card_biUnion_le_card_mul paid localError limit cap)

#print axioms gate
#print axioms charge

end RankShared
