import Std

namespace Cycles

/- Edges 1,...,m. With endpoints true and false, choosing d as
   descent gives state i = [i < d] for i=0,...,m. -/
def before (d i : Nat) := decide (i < d)

theorem uniqueDrop (d i : Nat) (hi : 0 < i) :
    (before d (i-1) = true ∧ before d i = false) ↔ i = d := by
  simp only [before,decide_eq_true_eq,decide_eq_false_iff_not]
  omega

/-- A true left guard puts the sole descent at a true guard.
    No true left guard gives an all-zero interior. -/
theorem left (g : Nat → Prop) (d i : Nat) (hi : 0 < i)
    (choice : d = 0 ∨ g d) :
    ¬ (before d (i-1) = true ∧ before d i = false ∧ ¬ g i) := by
  rintro ⟨ha,hb,h⟩
  have e := (uniqueDrop d i hi).mp ⟨ha,hb⟩
  rcases choice with hz|hg
  · omega
  · exact h (e.symm ▸ hg)

def source (r : Bool) (d i : Nat) : Bool :=
  if i = 1 then !r else before d (i-1)

def target (r : Bool) (m d i : Nat) : Bool :=
  if i = m then r else before d i

/-- The right owner can choose its whole interior without knowing the
    root. A failure implies that the left owner required no descent and
    that there is no right guard at which a descent could be placed. -/
theorem right (g : Nat → Prop) (r : Bool) (m d i : Nat)
    (hi : 1 ≤ i) (hd : 1 ≤ d) (he : d ≤ m)
    (choice : g d ∨ (d = 1 ∧ ∀ j, 1 ≤ j → j ≤ m → ¬ g j))
    (f : source r d i = true ∧ target r m d i = false ∧ ¬ g i) :
    r = false ∧ ∀ j, 1 ≤ j → j ≤ m → ¬ g j := by
  obtain ⟨a,b,c⟩ := f
  have u : i = d := by
    unfold source at a
    unfold target at b
    simp only [before] at a b
    split at a <;> split at b <;>
      (try simp only [decide_eq_true_eq,decide_eq_false_iff_not] at a b) <;> omega
  rcases choice with h|⟨h,gone⟩
  · exact (c (u.symm ▸ h)).elim
  · have e : i = 1 := u.trans h
    exact ⟨by simpa [source,e] using a, gone⟩

/-- Two distinct active shares leave a tie that can be switched. -/
theorem tie (a b c d : Nat) (budget : a+b+c+d ≤ 5)
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d) :
    min a b = 1 ∧ min c d = 1 ∧ ((a = 1 ∧ b = 1) ∨ (c = 1 ∧ d = 1)) := by
  omega

/-- At most three forbidden pairs leave a pair for the exceptional
    edge. The ordinary edges then extend from either endpoint. -/
theorem pair (a b c : Bool × Bool) :
    ∃ d : Bool × Bool, d ≠ a ∧ d ≠ b ∧ d ≠ c := by
  obtain ⟨a,a'⟩ := a
  obtain ⟨b,b'⟩ := b
  obtain ⟨c,c'⟩ := c
  have h : ∀ i j k l u v : Bool, ∃ x y : Bool,
      (x,y) ≠ (i,j) ∧ (x,y) ≠ (k,l) ∧ (x,y) ≠ (u,v) := by decide
  obtain ⟨x,y,g⟩ := h a a' b b' c c'
  exact ⟨(x,y),g⟩

/-- An edge with at most one forbidden pair extends in either
    direction and one choice of starting bit allows both successors. -/
theorem ordinary (P : Bool → Bool → Prop)
    (one : ∀ a b c d, ¬ P a b → ¬ P c d → a = c ∧ b = d) :
    (∀ a, ∃ b, P a b) ∧ (∀ b, ∃ a, P a b) ∧ (∃ a, ∀ b, P a b) := by
  classical
  constructor
  · intro a
    by_cases h : P a true
    · exact ⟨true,h⟩
    · exact ⟨false,Classical.byContradiction fun k => by
        have := (one _ _ _ _ h k).2
        contradiction⟩
  constructor
  · intro b
    by_cases h : P true b
    · exact ⟨true,h⟩
    · exact ⟨false,Classical.byContradiction fun k => by
        have := (one _ _ _ _ h k).1
        contradiction⟩
  · by_cases h : ∀ b, P true b
    · exact ⟨true,h⟩
    · obtain ⟨b,hb⟩ := Classical.not_forall.mp h
      exact ⟨false,fun d => Classical.byContradiction fun k => by
        have := (one _ _ _ _ hb k).1
        contradiction⟩

#print axioms uniqueDrop
#print axioms left
#print axioms right
#print axioms tie
#print axioms pair
#print axioms ordinary
end Cycles
