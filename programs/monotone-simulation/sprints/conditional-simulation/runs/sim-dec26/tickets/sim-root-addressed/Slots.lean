import Std

namespace RootSlots

def clip (m r s : Nat) (answer : Bool) : Bool :=
  decide (s > m+r) || (decide (s ≥ m) && answer)

variable {I J : Type}

def request (e : I → J → Prop) (a : J → Bool) : I → Prop :=
  fun i => ∃ j, e i j ∧ a j = true

/- One value per child. Different parents can use different enabling gates.
   At a node in its interval only the one-sided conditions are imposed. -/
theorem bind (e : I → J → Prop) (a ideal : J → Bool) (h : Bool)
    (m r s : Nat) (P : (I → Prop) → Bool)
    (mono : ∀ x y, (∀ i, x i → y i) → P x = true → P y = true)
    (available : ∀ j, a j = ideal j)
    (low : m ≤ s → s ≤ m+r → h = true →
      ∃ t, P t = true ∧ ∀ i, t i → request e ideal i)
    (high : m ≤ s → s ≤ m+r → h = false →
      ∃ t, P t = false ∧ ∀ i, request e ideal i → t i) :
    clip m r s (P (request e a)) = clip m r s h := by
  rw [show a = ideal from funext available]
  by_cases hor : s > m+r
  · simp [clip, hor]
  by_cases lo : s ≥ m
  · cases h with
    | true =>
      obtain ⟨t, ht, routes⟩ := low lo (by omega) rfl
      rw [mono t _ routes ht]
    | false =>
      obtain ⟨t, ht, routes⟩ := high lo (by omega) rfl
      have hf : P (request e ideal) = false := by
        cases hp : P (request e ideal) with
        | false => rfl
        | true =>
          have contra := mono _ _ routes hp
          rw [ht] at contra
          contradiction
      rw [hf]
  · simp [clip, lo]

/- On one data word the addressed root output increases with its unary
   input. Force the two outside values and test the two relevant diagonals. -/
theorem diagonal (m r w : Nat) (h : Bool) (g : Nat → Bool) (size : w ≤ m)
    (mono : ∀ u v, u ≤ v → g u = true → g v = true)
    (left : h = true → g (m-w) = true)
    (right : h = false → g (m+r-w) = false)
    (u : Nat) : clip m r (w+u) (g u) = clip m r (w+u) h := by
  by_cases hi : w+u > m+r
  · simp [clip, hi]
  by_cases lo : w+u ≥ m
  · cases h with
    | true => rw [mono (m-w) u (by omega) (left rfl)]
    | false =>
      cases hgu : g u with
      | false => rfl
      | true =>
        have bad := mono u (m+r-w) (by omega) hgu
        rw [right rfl] at bad
        contradiction
  · simp [clip, lo]

def next (m r k s : Nat) := min (m+r) (s-2*k)

theorem pair_yes (m r k s z : Nat) (enough : m ≤ s) (truePair : 2*k ≤ z) :
    m ≤ z + next m r k s := by unfold next; omega

theorem pair_no (m r k s z : Nat) (enough : s ≤ m+(r+1))
    (fit : 2*k ≤ m) (falsePair : z < 2*k) :
    z + next m r k s ≤ m+r := by unfold next; omega

#print axioms bind
#print axioms diagonal
#print axioms pair_yes
#print axioms pair_no
end RootSlots
