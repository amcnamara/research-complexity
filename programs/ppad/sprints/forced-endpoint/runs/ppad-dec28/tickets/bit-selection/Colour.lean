import Std

/- Endpoint transport for both constant-colour embeddings.  A vertex consists
   of a new Boolean followed by an old vertex. No finiteness is needed here. -/
namespace Selection

variable {V : Type} (S P : V → V) (s : V)

def Source : Prop := P s = s ∧ S s ≠ s ∧ P (S s) = s

def Answer (x : V) : Prop :=
  x ≠ s ∧ (P (S x) = x ↔ S (P x) ≠ x)

def blue (F : V → V) (x : Bool × V) : Bool × V := (false, F x.2)

theorem blue_source (h : Source S P s) :
    Source (blue S) (blue P) (false,s) := by
  simpa [Source, blue] using h

theorem blue_answers (x : Bool × V) :
    Answer (blue S) (blue P) (false,s) x ↔ x.1 = false ∧ Answer S P s x.2 := by
  rcases x with ⟨_ | _, u⟩ <;> simp [Answer, blue]

-- read is one vertex coordinate. It need only separate s and S s.
variable (read : V → Bool)

def redS (x : Bool × V) : Bool × V :=
  (true, if x.1 then S x.2 else s)

def redP (x : Bool × V) : Bool × V :=
  if x.1 = true ∧ read (S (P x.2)) = read x.2 then (true, P x.2)
  else (false, s)

theorem red_source (h : Source S P s) (sep : read (S s) ≠ read s) :
    Source (redS S s) (redP S P s read) (false,s) := by
  simp [Source, redS, redP, h.1, sep]

theorem red_out (u : V) :
    redP S P s read (redS S s (true,u)) = (true,u) ↔ P (S u) = u := by
  simp only [redS, redP, if_true, true_and]
  constructor
  · split <;> simp_all
  · intro e
    simp [e]

theorem red_in (h : Source S P s) (sep : read (S s) ≠ read s) (u : V) :
    redS S s (redP S P s read (true,u)) = (true,u) ↔
      S (P u) = u ∨ u = s := by
  simp only [redP, true_and]
  split
  · rename_i matchRead
    simp only [redS, if_true, Prod.mk.injEq, true_and]
    have ne : u ≠ s := by
      intro e
      subst u
      exact sep (by simpa [h.1] using matchRead)
    simp [ne]
  · rename_i mismatch
    have ne : S (P u) ≠ u := fun e => mismatch (congrArg read e)
    simp [redS, ne]
    exact eq_comm

theorem red_answers (h : Source S P s) (sep : read (S s) ≠ read s) (x : Bool × V) :
    Answer (redS S s) (redP S P s read) (false,s) x ↔
      x.1 = true ∧ Answer S P s x.2 := by
  rcases x with ⟨_ | _, u⟩
  · by_cases e : u = s <;> simp [Answer, redS, redP, h.1, sep, e, Ne.symm]
  · unfold Answer
    simp only [red_out, ne_eq, red_in S P s read h sep]
    by_cases e : u = s
    · simp [e, h.2.2]
    · simp [ne_eq, e]

#print axioms blue_source
#print axioms blue_answers
#print axioms red_source
#print axioms red_answers
end Selection
