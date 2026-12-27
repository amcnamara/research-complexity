import Std

/- The mode includes the position on one fixed input tail.  Coordinates are
   relative to the work head at the cut.  No tape equality outside the
   indicated safe region is assumed. -/
namespace Column

variable {σ Γ : Type}

inductive Act (σ Γ : Type) where
  | halt (answer : Bool)
  | update (state : σ) (symbol : Γ) (move : Int)

abbrev Step (σ Γ : Type) := σ → Γ → Act σ Γ

def replace (a : Int → Γ) (p : Int) (z : Γ) : Int → Γ :=
  fun x => if x = p then z else a x

def run (f : Step σ Γ) : Nat → σ → Int → (Int → Γ) → Option Bool
  | 0, _, _, _ => none
  | n+1, s, p, a =>
    match f s (a p) with
    | .halt b => some b
    | .update t z d => run f n t (p + d) (replace a p z)

/-- Record the first scan outside the safe interval, or the verdict if earlier. -/
inductive Seen where
  | timeout
  | verdict (b : Bool)
  | exit (p : Int)
  deriving DecidableEq

def first (f : Step σ Γ) (safe : Int → Bool) :
    Nat → σ → Int → (Int → Γ) → Seen
  | 0, _, _, _ => .timeout
  | n+1, s, p, a =>
    if safe p then
      match f s (a p) with
      | .halt b => .verdict b
      | .update t z d => first f safe n t (p + d) (replace a p z)
    else .exit p

theorem common (f : Step σ Γ) (safe : Int → Bool) (n : Nat)
    (s : σ) (p : Int) (a b : Int → Γ)
    (eq : ∀ x, safe x → a x = b x) :
    first f safe n s p a = first f safe n s p b := by
  induction n generalizing s p a b with
  | zero => rfl
  | succ n ih =>
    simp only [first]
    by_cases hp : safe p = true
    · simp only [hp, if_true, eq p hp]
      cases f s (b p) with
      | halt => rfl
      | update t z d =>
        apply ih
        intro x hx
        simp only [replace, eq x hx]
    · simp [hp]

theorem hitOrRun (f : Step σ Γ) (safe : Int → Bool) (n : Nat)
    (s : σ) (p : Int) (a : Int → Γ) :
    (∃ x, first f safe n s p a = .exit x) ∨
    first f safe n s p a =
      (match run f n s p a with
       | none => .timeout
       | some b => .verdict b) := by
  induction n generalizing s p a with
  | zero => exact Or.inr rfl
  | succ n ih =>
    simp only [first, run]
    by_cases hp : safe p = true
    · simp only [hp, if_true]
      cases f s (a p) with
      | halt => exact Or.inr rfl
      | update t z d => exact ih t (p+d) (replace a p z)
    · exact Or.inl ⟨p, by simp [hp]⟩

/-- Different completed verdicts force the same first exit on both runs. -/
theorem opposite (f : Step σ Γ) (safe : Int → Bool) (n : Nat)
    (s : σ) (p : Int) (a b : Int → Γ)
    (eq : ∀ x, safe x → a x = b x)
    (yes : run f n s p a = some true) (no : run f n s p b = some false) :
    ∃ x, first f safe n s p a = .exit x ∧ first f safe n s p b = .exit x := by
  have same := common f safe n s p a b eq
  rcases hitOrRun f safe n s p a with ⟨x,hx⟩ | ha
  · exact ⟨x, hx, same.symm.trans hx⟩
  rcases hitOrRun f safe n s p b with ⟨x,hx⟩ | hb
  · exact ⟨x, same.trans hx, hx⟩
  simp [yes] at ha
  simp [no] at hb
  simp [ha,hb] at same

#print axioms opposite
end Column
