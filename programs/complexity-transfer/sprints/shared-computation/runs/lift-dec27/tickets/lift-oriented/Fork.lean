import Std

/-! Local checks for the exact promised game and the fork count. -/
namespace Fork

theorem dominated {ι : Type} (r : (ι → Prop) → Prop)
    (h : ∀ a b, (∀ i, a i → b i) → r a → r b) (a s : ι → Prop) :
    ((r a ∧ ∀ i, a i → s i) → r s) ∧
    (r s → (r a ∨ ∃ i, s i ∧ ¬ a i)) := by
  constructor
  · rintro ⟨hr, ha⟩
    exact h a s ha hr
  intro hs
  by_cases hi : ∃ i, s i ∧ ¬ a i
  · exact Or.inr hi
  · exact Or.inl (h s a (fun i si => Classical.byContradiction fun ni =>
      hi ⟨i, si, ni⟩) hs)

def control (x p q : Bool) : Bool := p && (q || x)

theorem both (x y : Bool) :
    control x y false = (x && y) ∧ control x true y = (x || y) := by
  cases x <;> cases y <;> decide

def gate (orGate x y : Bool) := if orGate then x || y else x && y

/-- Before and after a first merge the only nonconstant unary monotone
    Boolean map is the identity. The same gate cannot give both outputs. -/
theorem incompatible (b : Bool)
    (hAnd : ∀ x y, gate b x y = (x && y))
    (hOr : ∀ x y, gate b x y = (x || y)) : False := by
  have h := (hAnd true false).symm.trans (hOr true false)
  contradiction

/-- At separation h, either both children reach j or there is a route
    via a distinct vertex p and a child k outside the two reserved sites. -/
theorem alternatives (i j t h : Nat) (hi : 0 < i) (ht : i < t)
    (h₂ : 2 ≤ h) (hj : j ≤ t + h) :
    (i < j ∧ j < i + h) ∨
    (∃ p k : Nat, p ≤ t ∧ p ≠ i ∧ p ≤ k ∧ k ≤ p + 1 ∧
      k ≠ i ∧ k ≠ i+1 ∧ k ≤ j ∧ j < k+h) := by
  by_cases hl : j ≤ i
  · exact Or.inr ⟨min j (i-1), min j (i-1), by omega⟩
  by_cases hr : i + h ≤ j
  · exact Or.inr ⟨max (i+1) (j-h), max (i+1) (j-h) + 1, by omega⟩
  exact Or.inl (by omega)

#print axioms dominated
#print axioms both
#print axioms incompatible
#print axioms alternatives
end Fork
