import Std

/-!
The three consecutive cuts on a level and the exact step count.
Faces, masks and supports are hypotheses from the exchange argument.
-/
namespace Adjacent

def cut (r h a : Nat) : Prop := a ≤ 2*r+h

/-- At rank i, flipping the answer alone changes exactly the odd
cut with index i. Include all addresses, even out-of-range ones. -/
theorem fixed (i a : Nat) (other : a ≠ 2*i+1) :
    cut i 1 a ↔ cut i 0 a := by
  unfold cut
  omega

theorem equalities (i j : Nat) (h : 0 < i) :
    (cut j 0 (2*(i-1)+1) ↔ i ≤ j) ∧
    (cut j 0 (2*i) ↔ i ≤ j) ∧
    (cut j 0 (2*i+1) ↔ i < j) := by
  unfold cut
  omega

/-- In a stationary step each loss is exposed by the lower and middle
answers together, or by the remaining level test when all other answers
are supplied. Left and right stand for mandatory direct support. -/
theorem expose (i j : Nat) (n : j ≤ i) (left right : Prop)
    (middle : ¬cut j 0 (2*i) → left)
    (level : j = i → (∀ a, a ≠ 2*i+1 → (cut i 1 a ↔ cut j 0 a)) → right) :
    (left ∧ j < i) ∨ (right ∧ j = i) := by
  rcases Nat.lt_or_eq_of_le n with e | e
  · exact Or.inl ⟨middle (by unfold cut; omega), e⟩
  · subst j
    exact Or.inr ⟨level rfl (fun a h => fixed i a h),rfl⟩

/-- A proof for the even cut or its previous odd cut can be used.
The guard is required only at its own rank. -/
theorem advance (i j k : Nat) (n : j ≤ k)
    (c : cut j 0 (2*i) ∨ (0 < i ∧ cut j 0 (2*(i-1)+1)))
    (g : j = i → False) : i+1 ≤ k := by
  have ne : j ≠ i := g
  unfold cut at c
  omega

def active (r : Nat → Nat) : Nat → Nat
  | 0 => 0
  | t+1 => active r t + if r t < r (t+1) then 1 else 0

theorem bound (r : Nat → Nat) (t : Nat)
    (inc : ∀ i, i < t → r i ≤ r (i+1)) :
    active r t + r 0 ≤ r t := by
  induction t with
  | zero => simp [active]
  | succ t ih =>
    have a := ih (fun i h => inc i (by omega))
    have b := inc t (by omega)
    rw [active]
    split <;> omega

theorem allSteps (r : Nat → Nat) (t : Nat)
    (moves : ∀ i, i < t → r i+1 ≤ r (i+1)) :
    t + r 0 ≤ r t := by
  induction t with
  | zero => simp
  | succ t ih =>
    have a := ih (fun i h => moves i (by omega))
    have b := moves t (by omega)
    omega

#print axioms equalities
#print axioms expose
#print axioms advance
#print axioms bound
#print axioms allSteps
end Adjacent
