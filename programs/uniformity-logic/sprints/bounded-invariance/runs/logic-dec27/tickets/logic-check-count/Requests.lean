import Std

/-! Named one-way heads on positions 0 through m+1. The list below is a
    mathematical record of the branching sites, never a stored work tape. -/
namespace CensusCheck

structure Heads where
  first : Nat
  second : Nat

def lo (a : Heads) := min a.first a.second
def hi (a : Heads) := max a.first a.second

def Step (m : Nat) (a b : Heads) : Prop :=
  (a.first ≤ b.first ∧ b.first ≤ a.first + 1 ∧ b.first ≤ m + 1) ∧
  (a.second ≤ b.second ∧ b.second ≤ a.second + 1 ∧ b.second ≤ m + 1)

variable {m : Nat} {a b : Heads}

theorem endpoints (h : Step m a b) :
    lo a ≤ lo b ∧ lo b ≤ lo a + 1 ∧
    hi a ≤ hi b ∧ hi b ≤ hi a + 1 ∧ hi b ≤ m + 1 := by
  unfold Step at h
  unfold lo hi
  omega

/-- Include the final transition. The right marker is supplied without a choice. -/
def fresh (m : Nat) (a b : Heads) : List Nat :=
  if hi a < hi b ∧ hi b ≤ m then [hi b] else []

/-- Every newly visible position is either the marker or a requested position.
    In particular two coincident heads can move to a disjoint singleton. -/
theorem cover (h : Step m a b) {z : Nat} (hz : lo b ≤ z ∧ z ≤ hi b) :
    (lo a ≤ z ∧ z ≤ hi a) ∨ z = m + 1 ∨ z ∈ fresh m a b := by
  have := endpoints h
  by_cases old : z ≤ hi a
  · exact Or.inl (by omega)
  by_cases mark : z = m + 1
  · exact Or.inr (Or.inl mark)
  right
  right
  have cond : hi a < hi b ∧ hi b ≤ m := by omega
  rw [fresh, if_pos cond, List.mem_singleton]
  omega

variable {Symbol : Type}

/-- The functions are inspected only on the closed window. -/
def Agrees (a : Heads) (buf w : Nat → Symbol) : Prop :=
  ∀ z, lo a ≤ z ∧ z ≤ hi a → buf z = w z

def update (m : Nat) (a : Heads) (buf : Nat → Symbol)
    (bit marker : Symbol) (z : Nat) : Symbol :=
  if z ≤ hi a then buf z else if z ≤ m then bit else marker

theorem retain (h : Step m a b) {buf w : Nat → Symbol} {bit marker : Symbol}
    (old : Agrees a buf w) (new : ∀ z ∈ fresh m a b, bit = w z)
    (endmark : marker = w (m+1)) :
    Agrees b (update m a buf bit marker) w := by
  intro z hz
  have := endpoints h
  unfold update
  split
  · exact old z (by omega)
  · split
    · apply new
      rcases cover h hz with prior | edge | requested
      · omega
      · omega
      · exact requested
    · have e : z = m + 1 := by omega
      rw [e]
      exact endmark

inductive Trace (m : Nat) : Heads → List Nat → Prop
  | initial : Trace m ⟨0, 0⟩ []
  | advance {a b : Heads} {rs : List Nat} (past : Trace m a rs) (h : Step m a b) :
      Trace m b (rs ++ fresh m a b)

variable {rs : List Nat}

/-- The transcript is an ordered list, so this also checks multiplicities. -/
theorem requests (t : Trace m a rs) :
    rs = List.range' 1 (min m (hi a)) := by
  induction t with
  | initial => simp [hi]
  | @advance a b rs _ h ih =>
    have := endpoints h
    rw [ih, fresh]
    split
    · have e : min m (hi b) = min m (hi a) + 1 := by omega
      rw [e, List.range'_1_concat, show 1 + min m (hi a) = hi b by omega]
    · rw [List.append_nil, show min m (hi a) = min m (hi b) by omega]

def suffix (m : Nat) (a : Heads) :=
  List.range' (1 + min m (hi a)) (m - min m (hi a))

theorem completed (t : Trace m a rs) :
    rs ++ suffix m a = List.range' 1 m := by
  rw [requests t, suffix, List.range'_append_1]
  rw [show min m (hi a) + (m - min m (hi a)) = m by omega]

theorem once (t : Trace m a rs) :
    (rs ++ suffix m a).Nodup ∧ (rs ++ suffix m a).length = m := by
  rw [completed t]
  exact ⟨List.nodup_range', List.length_range'⟩

#print axioms endpoints
#print axioms cover
#print axioms retain
#print axioms requests
#print axioms completed
#print axioms once
end CensusCheck
