import Std

/- Two independent parts of answer.md. The gate bounds for a change of
   one table value and for adding a fresh variable are hypotheses here. -/
namespace FeedbackExact

theorem crossing (cost : Nat → Nat) (s step last : Nat)
    (start : cost 0 ≤ s) (hard : s < cost last)
    (change : ∀ i < last, cost (i+1) ≤ cost i + step) :
    ∃ i < last, cost i ≤ s ∧ s < cost i + step := by
  induction last with
  | zero => omega
  | succ k ih =>
    by_cases h : cost k ≤ s
    · exact ⟨k, by omega, h, Nat.lt_of_lt_of_le hard (change k (by omega))⟩
    obtain ⟨i, hi, hc, hj⟩ := ih (by omega) (fun i hi => change i (by omega))
    exact ⟨i, by omega, hc, hj⟩

variable (can : Nat → Nat → Prop)

theorem unitSteps (one : ∀ i c, can i c → can (i+1) (c+1))
    (s fuel i c : Nat) (start : can i c) (below : c ≤ s) (room : s ≤ c + fuel) :
    ∃ j ≤ i + fuel, can j s := by
  induction fuel generalizing i c with
  | zero =>
    have h : s = c := by omega
    exact ⟨i, by omega, h.symm ▸ start⟩
  | succ k ih =>
    by_cases h : s = c
    · exact ⟨i, by omega, h.symm ▸ start⟩
    obtain ⟨j, hj, hc⟩ := ih _ _ (one _ _ start) (by omega) (by omega)
    exact ⟨j, by omega, hc⟩

/-- A nonconstant function can be extended by one variable with exact
    increment one, or with an increment in the interval [2,4]. -/
theorem fill (one : ∀ i c, can i c → can (i+1) (c+1))
    (jump : ∀ i c, can i c → ∃ d, c+2 ≤ d ∧ d ≤ c+4 ∧ can (i+1) d)
    (s fuel i c : Nat) (start : can i c) (below : c ≤ s)
    (room : s + 3 ≤ c + 2*fuel) :
    ∃ j ≤ i + fuel, can j s := by
  induction fuel generalizing i c with
  | zero => omega
  | succ k ih =>
    by_cases small : s ≤ c+3
    · exact unitSteps can one s (k+1) i c start below (by omega)
    obtain ⟨d,hlo,hhi,hd⟩ := jump i c start
    obtain ⟨j,hj,hc⟩ := ih _ _ hd (by omega) (by omega)
    exact ⟨j, by omega, hc⟩

/-- At a positive input with unique outside completion, a trace recording
    the answer cannot have two outside points even if its row set is large. -/
theorem uniqueOutside {A B : Type} (accept : A → B → Prop)
    (row : A → Prop) (outside : B → Prop) (x : A) (y : B)
    (hx : row x) (hy : outside y)
    (live : accept x y) (only : ∀ z, accept x z → z = y)
    (mono : ∀ a b c d, row a → outside b → row c → outside d →
      (accept a b ↔ accept c d)) :
    ∀ z, outside z → z = y := by
  intro z hz
  exact only z ((mono x y x z hx hy hx hz).mp live)

/-- A raw coordinate not fixed by a Boolean cylinder gives two points. -/
theorem allPinned {I : Type} (fixed : I → Prop) (pattern y : I → Bool)
    (only : ∀ z : I → Bool, (∀ i, fixed i → z i = pattern i) → z = y) :
    ∀ i, fixed i := by
  classical
  intro i
  by_cases h : fixed i
  · exact h
  let z : I → Bool := fun j => if j = i then !(y i) else pattern j
  have he : z = y := only z (by
    intro j hj
    have hn : j ≠ i := fun e => h (e ▸ hj)
    simp [z, hn])
  have hi := congrFun he i
  simp [z] at hi

#print axioms crossing
#print axioms unitSteps
#print axioms fill
#print axioms uniqueOutside
#print axioms allPinned
end FeedbackExact
