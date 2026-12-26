import Std

namespace Descending

/-- One input to a NOT gate, recorded in topological order. -/
structure Row where
  base : Bool
  actual : Bool
  frozen : Bool

def aligned : List Row → Bool → Bool → Prop
  | [], actualOut, frozenOut => actualOut = frozenOut
  | h :: t, a, f => h.actual = h.frozen ∧
      (h.actual = h.base → aligned t a f)

/-- The actual bit string is at most the base string lexicographically. -/
def nonrise : List Row → Prop
  | [] => True
  | h :: t => h.actual.toNat ≤ h.base.toNat ∧
      (h.actual = h.base → nonrise t)

def equal : List Row → Prop
  | [] => True
  | h :: t => h.actual = h.base ∧ equal t

def vote : List Row → Bool → Bool
  | [], f => f
  | h :: t, f => if h.base then h.frozen && vote t f else h.frozen || vote t f

/-- Later frozen signals are unrestricted after the first difference. -/
theorem odd (rows : List Row) (a f : Bool)
    (ha : aligned rows a f) (hb : nonrise rows) :
    vote rows f = true ↔ equal rows ∧ a = true := by
  induction rows with
  | nil => simp_all [aligned, vote, equal]
  | cons head tail ih =>
    rcases head with ⟨base, actual, frozen⟩
    simp only [aligned] at ha
    rcases ha with ⟨rfl, rest⟩
    cases base <;> cases actual <;>
      simp_all [nonrise, vote, equal]

/-- A list of draws with counts, after clearing a common denominator.
    The natural argument u is a cap on the sum of rank values. -/
def declines (mass : Nat) : Nat → List Nat → Prop
  | _, [] => True
  | u, v :: t => 12*v + mass < 12*u ∧ declines mass v t

theorem budget (mass u : Nat) (values : List Nat)
    (h : declines mass u values) : values.length * mass ≤ 12*u := by
  induction values generalizing u with
  | nil => simp
  | cons v tail ih =>
    rw [declines] at h
    have := ih v h.2
    rw [List.length_cons, Nat.add_mul, Nat.one_mul]
    omega

theorem stop (mass u q : Nat) (values : List Nat)
    (cap : u < 2^q * mass) (length : 12 * 2^q ≤ values.length) :
    ¬ declines mass u values := by
  intro h
  have upper := budget mass u values h
  have lower := Nat.mul_le_mul_right mass length
  rw [Nat.mul_assoc] at lower
  omega

#print axioms odd
#print axioms budget
#print axioms stop

end Descending
