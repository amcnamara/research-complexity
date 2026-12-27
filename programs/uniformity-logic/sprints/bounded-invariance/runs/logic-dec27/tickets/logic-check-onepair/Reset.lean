import Std

/-! Addresses in a single read-only word. None denotes a missing bit.
The auxiliary head is equal to the trailer throughout the history phase. -/
namespace ForcedHistory
abbrev Tape := Nat → Option Bool

def start (t w i : Nat) := t + 1 + w * i

/-- After the old header, sample exactly the cell starts. No condition
on the intervening bits is required for locating the new header. -/
theorem boundary (a : Tape) (t w k j : Nat)
    (old : ∀ i < k, a (start t w i) = some true)
    (header : a (start t w k) = some false)
    (walk : ∀ i < j, a (start t w i) = some true)
    (stop : a (start t w j) = some false) : j = k := by
  rcases Nat.lt_trichotomy j k with h | h | h
  · have := old j h
    simp_all
  · exact h
  · have := walk k h
    simp_all

/-- Initial check against the root. A completed scan consumes d pairs.
Missing proposal bits can cause rejection before this stop. -/
theorem initial (a : Tape) (t d j : Nat)
    (old : ∀ i < d, a (t + i) = some true)
    (header : a (t+d) = some false)
    (walk : ∀ i < j, a (t+i) = some true)
    (stop : a (t+j) = some false) : j = d := by
  rcases Nat.lt_trichotomy j d with h | h | h
  · have := old j h
    simp_all
  · exact h
  · have := walk d h
    simp_all

def Ones (a : Tape) (lo hi : Nat) :=
  ∀ i, lo ≤ i → i < hi → a i = some true

/-- Starting with the reset interval [s,s+d), the two leader-only moves
are legal only on ones. Even between them the interval is a row of ones. -/
theorem strip (a : Tape) (s d : Nat) (pos : 0 < d)
    (header : a s = some false) (old : Ones a (s+1) (s+d))
    (one : a (s+d) = some true) (two : a (s+d+1) = some true) :
    ¬ Ones a s (s+d) ∧
    (s+d) - (s+1) = d-1 ∧ (s+d+1) - (s+1) = d ∧ (s+d+2) - (s+1) = d+1 ∧
    Ones a (s+1) (s+d+1) ∧ Ones a (s+1) (s+d+2) := by
  have full : Ones a (s+1) (s+d+2) := by
    intro i lo hi
    rcases Nat.lt_or_ge i (s+d) with h|h
    · exact old i lo h
    · have : i = s+d ∨ i = s+d+1 := by omega
      rcases this with e|e <;> rw [e] <;> assumption
  refine ⟨?_, by omega, by omega, by omega, ?_, full⟩
  · intro bad
    have := bad s (Nat.le_refl _) (by omega)
    rw [header] at this
    contradiction
  · exact fun i lo hi => full i lo (by omega)

/-- The schedule is indexed by the verified prefix, not by the length of
the proposed input. A missing demand is the final end check. -/
inductive Complete (ask : List Bool → Option Bool) :
    List Bool → List Bool → Prop
  | done {p} : ask p = none → Complete ask p []
  | take {p x xs} : ask p = some x → Complete ask (p ++ [x]) xs →
      Complete ask p (x :: xs)

theorem unique {ask : List Bool → Option Bool} {p x y : List Bool}
    (a : Complete ask p x) (b : Complete ask p y) : x = y := by
  induction a generalizing y with
  | done h =>
    cases b with
    | done => rfl
    | take h' _ => rw [h] at h'; contradiction
  | take h _ ih =>
    cases b with
    | done h' => rw [h] at h'; contradiction
    | take h' tail =>
      rw [h] at h'
      cases h'
      rw [ih tail]

#print axioms boundary
#print axioms initial
#print axioms strip
#print axioms unique
end ForcedHistory
