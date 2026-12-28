import Std

/- Fixed proposed row sequence. Each state is an abstract single-tape
   configuration. An update on a forbidden row is irrelevant. -/
namespace ClockBit
variable {I A S : Type}
variable (allow : I → A → S → Prop) (move : I → A → S → S)

def onTape (i : I) : List A → S → Prop
  | [], _ => True
  | a :: as, s => allow i a s ∧ onTape i as (move i a s)

def together : List A → (I → S) → Prop
  | [], _ => True
  | a :: as, s => (∀ i, allow i a (s i)) ∧
      together as (fun i => move i a (s i))

theorem project (as : List A) (s : I → S) :
    together allow move as s ↔ ∀ i, onTape allow move i as (s i) := by
  induction as generalizing s with
  | nil => simp [together, onTape]
  | cons a as ih =>
    rw [together, ih]
    constructor
    · exact fun h i => ⟨h.1 i, h.2 i⟩
    · exact fun h => ⟨fun i => (h i).1, fun i => (h i).2⟩

-- The same list witnesses both the global test and all tape tests.
theorem bounded (control : List A → Prop) (s : I → S) (H : Nat) :
    (∃ as, as.length ≤ H ∧ control as ∧ together allow move as s) ↔
    (∃ as, as.length ≤ H ∧ control as ∧ ∀ i, onTape allow move i as (s i)) := by
  simp only [project]

theorem separateFails :
    (∀ i : Bool, ∃ a : Bool, a = i) ∧ ¬(∃ a : Bool, ∀ i : Bool, a = i) := by
  constructor
  · exact fun i => ⟨i, rfl⟩
  · rintro ⟨a, h⟩
    exact Bool.false_ne_true ((h false).symm.trans (h true))

#print axioms project
#print axioms bounded
#print axioms separateFails
end ClockBit
