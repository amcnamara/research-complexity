import Std

namespace Region.Lists

variable {P R Z : Type}

/-- The column extension property transports equality of a row and
    an old linear combination from the chosen positions to all
    positions that were still available. -/
def spans (slot free : P → Prop) (row : P → Z) (old : R → P → Z) : Prop :=
  ∀ r, (∀ j, slot j → row j = old r j) → ∀ j, free j → row j = old r j

/-- Earlier slots have taken fewer positions than the distance.
    No combination on the new slot gives the projected row. -/
theorem fresh (slot free : P → Prop) (row : P → Z) (old : R → P → Z)
    (taken : List P) (limit : Nat) (few : taken.length < limit)
    (cover : spans slot (fun j => free j ∧ j ∉ taken) row old)
    (far : ∀ r (xs : List P), (∀ j, free j → j ∉ xs → row j = old r j) →
        limit ≤ xs.length) :
    ∀ r, ¬∀ j, slot j → row j = old r j := by
  exact fun r h => Nat.not_le_of_lt few
    (far r taken (fun j fj out => cover r h j ⟨fj,out⟩))

/-- Number of alternatives left outside the joint representation,
    then size of its coordinate set. -/
def score (budget remaining size : Nat) := remaining * (budget+1) + size

theorem descend (budget r t r' t' : Nat) (bounded : t' ≤ budget)
    (step : r' < r ∨ (r' = r ∧ t' < t)) :
    score budget r' t' < score budget r t := by
  unfold score
  rcases step with less | ⟨eq,less⟩
  · have := Nat.mul_le_mul_right (budget+1) (Nat.succ_le_of_lt less)
    rw [Nat.succ_mul] at this
    omega
  · rw [eq]; omega

variable {A : Type}

/-- Dropping unresolved small alternatives is safe when none is
    true. Selected projections are only necessary tests. -/
theorem project (atom known dense : A → Prop) (pass : ∃ i, atom i)
    (small : A → Prop) (off : ∀ i, small i → atom i → known i)
    (large : ∀ i, ¬small i → atom i → dense i) :
    (∃ i, small i ∧ known i) ∨ ∃ i, ¬small i ∧ dense i := by
  obtain ⟨i,h⟩ := pass
  by_cases b : small i
  · exact Or.inl ⟨i,b,off i b h⟩
  · exact Or.inr ⟨i,b,large i b h⟩

/-- Learning the shift specifies an equation for the whole old row,
    even though its raw coordinates can vary on subsequent words. -/
theorem shift (center err target : P → Z) (add : Z → Z → Z)
    (sub : Z → Z → Z) (cancel : ∀ u v, sub (add u v) v = u)
    (yes : ∀ p, add (center p) (err p) = target p) :
    ∀ p, center p = sub (target p) (err p) := by
  intro p
  rw [← yes p, cancel]

#print axioms fresh
#print axioms descend
#print axioms project
#print axioms shift
end Region.Lists
