import Std

namespace HalfLabels

-- l = m-1, w counts ones in the old tail. An equal split goes to zero.
def rounded (l w : Nat) : Bool := decide (l < 2*w)

theorem cover (l w : Nat) (h : w ≤ l) :
    (if rounded l w then l-w else w) ≤ l/2 ∧ l/2 ≤ (l+1)/2 := by
  simp only [rounded, decide_eq_true_eq]
  split <;> omega

-- Group i has the two times 2i+1 and 2i+2.
def red (t : Nat) : Prop := 3 ≤ t ∧ t < 7
def ones (t : Nat) : Prop := 5 ≤ t
def edge (d : Nat) (present : Nat → Prop) (t : Nat) : Prop :=
  t < 2*d+1 ∨ ∃ i, d < i ∧ i < 4 ∧ present i ∧ t = 2*i+1

theorem launch (d : Nat) (present : Nat → Prop) : edge d present 0 :=
  Or.inl (by omega)

theorem same_group (i : Nat) :
    (red (2*i+1) ↔ (i = 1 ∨ i = 2)) ∧
    (red (2*i+2) ↔ red (2*i+1)) ∧
    (ones (2*i+1) ↔ 2 ≤ i) ∧ (ones (2*i+2) ↔ ones (2*i+1)) := by
  unfold red ones
  omega

theorem even_edge (i d : Nat) (p : Nat → Prop) :
    edge d p (2*i) ↔ i ≤ d := by
  constructor
  · rintro (a | ⟨j, _, _, _, eq⟩) <;> omega
  · intro le
    exact Or.inl (by omega)

theorem odd_edge (i d : Nat) (p : Nat → Prop) (hi : i < 4) :
    edge d p (2*i+1) ↔ i < d ∨ (d < i ∧ p i) := by
  constructor
  · rintro (a | ⟨j, dj, _, pj, eq⟩)
    · exact Or.inl (by omega)
    · have e : j = i := by omega
      subst j
      exact Or.inr ⟨dj,pj⟩
  · rintro (a | ⟨di,pi⟩)
    · exact Or.inl (by omega)
    · exact Or.inr ⟨i,di,hi,pi,rfl⟩

-- For positive time t+1 the two tests are edge t and edge (t+1).
def source (d : Nat) (p : Nat → Prop) (t : Nat) := ¬edge d p t ∧ edge d p (t+1)
def sink (d : Nat) (p : Nat → Prop) (t : Nat) := edge d p t ∧ ¬edge d p (t+1)

theorem classify (i d : Nat) (p : Nat → Prop) (hi : i < 4) :
    (source d p (2*i) ↔ d < i ∧ p i) ∧
    (sink d p (2*i) ↔ i = d) ∧
    ¬source d p (2*i+1) ∧
    (sink d p (2*i+1) ↔ d < i ∧ p i) := by
  unfold source sink
  rw [even_edge, odd_edge i d p hi,
      show 2*i+1+1 = 2*(i+1) by omega, even_edge]
  by_cases h : p i <;> simp [h] <;> omega

theorem represented (i d : Nat) (p : Nat → Prop) (hi : i < 4)
    (first : p d) (minimal : ∀ j, p j → d ≤ j) :
    (sink d p (2*i) ∨ sink d p (2*i+1)) ↔ p i := by
  obtain ⟨_, odd, _, even⟩ := classify i d p hi
  rw [odd, even]
  constructor
  · rintro (rfl | ⟨_, good⟩) <;> assumption
  · intro pi
    rcases Nat.eq_or_lt_of_le (minimal i pi) with e | l
    · exact Or.inl e.symm
    · exact Or.inr ⟨l, pi⟩

#print axioms cover
#print axioms same_group
#print axioms classify
#print axioms represented
end HalfLabels
