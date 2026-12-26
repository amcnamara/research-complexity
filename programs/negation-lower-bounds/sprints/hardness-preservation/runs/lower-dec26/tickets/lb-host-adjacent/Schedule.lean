import Std

/-!
Deterministic part of the moving image argument. A loss either
raises rank at the full extension or spends one image position.
-/
namespace Adjacent.Schedule

theorem clear {p count before after a d span slack gain : Nat}
    (lit : a ≤ before) (cap : before ≤ p + count) (width : span ≤ d)
    (exchange : p + count + gain ≤ after + 2*slack + 1)
    (step : gain ≥ d + 2*slack + 1) : a + span ≤ after := by
  omega

/-- The full extension can keep all old positions when rank rises.
At equality the level test certifies the deletion itself as a yes word. -/
theorem step {i j top remaining : Nat} (yes : Prop)
    (leTop : j ≤ top) (first : i ≤ j)
    (guard : j = i → yes)
    (room : 0 < remaining) :
    (i+1 ≤ top) ∨ (j = i ∧ yes ∧ remaining - 1 + 1 ≤ remaining) := by
  by_cases e : j = i
  · exact Or.inr ⟨e, guard e, by omega⟩
  · exact Or.inl (by omega)

theorem odd {i j bit : Nat} (h : bit ≤ 1) (a : 2*i+1 ≤ 2*j+bit) :
    i ≤ j ∧ (j = i → bit = 1) := by
  omega

/-- The lower odd alone can pass one rank down on a true deletion. -/
theorem boundary (i : Nat) (p : 0 < i) :
    2*(i-1)+1 ≤ 2*(i-1)+1 ∧ ¬i ≤ i-1 := by
  omega

theorem telescope (r rem : Nat → Nat) (T : Nat)
    (move : ∀ t, t < T →
      (r t + 1 ≤ r (t+1) ∧ rem (t+1) ≤ rem t) ∨
      (r t = r (t+1) ∧ rem (t+1) + 1 ≤ rem t)) :
    T + r 0 + rem T ≤ r T + rem 0 := by
  induction T with
  | zero => simp
  | succ T ih =>
    have a := ih (fun t h => move t (by omega))
    have b := move T (by omega)
    omega

#print axioms clear
#print axioms step
#print axioms odd
#print axioms boundary
#print axioms telescope
end Adjacent.Schedule
