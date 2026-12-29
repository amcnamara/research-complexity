import Std

namespace HalfOrientation

-- First four positive times reserve a choice of sink.
-- Pair (i,j) occupies adjacent times tail i j and tail i j + 1.
def tail (i j : Nat) := 5 + 2*(4*i+j)
def edge (d : Nat) (S T : Nat → Prop) (t : Nat) : Prop :=
  t ≤ d ∨ ∃ i j, i < 4 ∧ j < 4 ∧ S i ∧ T j ∧ t = tail i j

variable {d : Nat} (S T : Nat → Prop) (hd : d < 4)

theorem primary (t : Nat) (ht : t < 4) :
    (edge d S T t ∧ ¬edge d S T (t+1) ↔ t = d) ∧
    ¬(¬edge d S T t ∧ edge d S T (t+1)) := by
  have initial (n : Nat) (hn : n ≤ 4) : edge d S T n ↔ n ≤ d := by
    constructor
    · rintro (a | ⟨i,j,_,_,_,_,b⟩)
      · exact a
      · unfold tail at b
        omega
    · exact Or.inl
  rw [initial t (by omega), initial (t+1) (by omega)]
  omega

include hd in
theorem detached (i j : Nat) (hi : i < 4) (hj : j < 4) :
    5 ≤ tail i j ∧ tail i j + 1 ≤ 36 ∧
    ¬edge d S T (tail i j - 1) ∧
    (edge d S T (tail i j) ↔ S i ∧ T j) ∧
    ¬edge d S T (tail i j + 1) := by
  unfold edge tail
  refine ⟨by omega, by omega, ?_, ?_, ?_⟩
  · rintro (a | ⟨u,v,_,_,_,_,b⟩) <;> omega
  · constructor
    · rintro (a | ⟨u,v,hu,hv,s,t,b⟩)
      · omega
      · have l : u = i := by omega
        have r : v = j := by omega
        exact ⟨l ▸ s, r ▸ t⟩
    · rintro ⟨s,t⟩
      exact Or.inr ⟨i,j,hi,hj,s,t,rfl⟩
  · rintro (a | ⟨u,v,_,_,_,_,b⟩) <;> omega

theorem layout (t : Nat) (low : 5 ≤ t) (high : t ≤ 36) :
    ∃ i j, i < 4 ∧ j < 4 ∧ (t = tail i j ∨ t = tail i j + 1) := by
  unfold tail
  refine ⟨(t-5)/8, ((t-5)/2)%4, ?_, ?_, ?_⟩ <;> omega

-- The taps in the base case determine membership at both ends.
theorem interval (t i j : Nat) (lo : 1 ≤ i) :
    (i-1 ≤ t ∧ ¬j ≤ t ↔ i ≤ t+1 ∧ t+1 ≤ j) ∧
    (i+1 ≤ t+1 ∧ ¬j+2 ≤ t+1 ↔ i ≤ t ∧ t ≤ j) := by omega

#print axioms primary
#print axioms detached
#print axioms layout
#print axioms interval
end HalfOrientation
