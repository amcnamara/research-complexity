import Mathlib.Data.Nat.Basic

/-! At a fixed raw input expose the NOT outputs as independent supplies.
    The rest of the physical computation is positive in them. -/
namespace RecodeReview

variable {I Z : Type}

def rises (F : (I → Prop) → Z → Prop) : Prop :=
  ∀ s t, (∀ i, s i → t i) → ∀ z, F s z → F t z

/-- The two branch wires at each level extend every active history.
    There is no consistency assumption on a pair of wires. -/
def live (c s r : I → Prop) : Prop :=
  ∀ i, (r i → c i) ∧ (¬r i → s i)

/-- entry includes the final comparison and any fallback computation.
    Fix it at the *actual* supplies for this invocation. -/
def decision (c s : I → Prop) (word : Z → Prop)
    (entry : Z → (I → Prop) → Prop) : Prop :=
  ∃ r z, live c s r ∧ word z ∧ entry z r

/-- On the positive witness a zero supply suffices, irrespective of
    all other replacements and even of the terminal computation. -/
theorem missing (C : (I → Prop) → I → Prop) (mono : rises C)
    (extreme : ∀ j, ¬ C (fun _ => True) j)
    (s : I → Prop) (i : I) (absent : ¬s i)
    (word : Z → Prop) (entry : Z → (I → Prop) → Prop) :
    ¬decision (C s) s word entry := by
  rintro ⟨r, _, runs, _, _⟩
  apply absent
  apply (runs i).2
  intro right
  exact extreme i (mono s (fun _ => True) (fun _ _ => trivial) i ((runs i).1 right))

/-- On the negative witness every supplied one creates a live word
    strictly below the all-ones maximum. The genuine final prefix stays
    enabled. Only the strict part of the final comparison is required. -/
theorem extra [DecidableEq I] (C : (I → Prop) → I → Prop) (mono : rises C)
    (extreme : ∀ j, C (fun _ => False) j)
    (word : (I → Prop) → Z → Prop) (positive : rises word)
    (z : Z) (honest : word (fun _ => False) z)
    (s : I → Prop) (i : I) (present : s i)
    (entry : Z → (I → Prop) → Prop)
    (strict : ∀ r, (∃ j, ¬r j) → entry z r) :
    decision (C s) s (word s) entry := by
  have low : ∀ j, False → s j := fun _ h => h.elim
  refine ⟨fun j => j ≠ i, z, ?_, positive _ _ low z honest, ?_⟩
  · intro j
    constructor
    · intro _
      exact mono _ _ low j (extreme j)
    · intro left
      by_cases eq : j = i
      · exact eq.symm ▸ present
      · exact False.elim (left eq)
  · exact strict _ ⟨i, fun h => h rfl⟩

/-- x and y are weights shifted by v. Low and high are the two clamped
    score contributions. No unit-step condition is used. -/
theorem sameHistory (x y q span low high : ℕ) (pos : 0 < span)
    (order : low ≤ high)
    (equal : low + q*x/span = high + q*y/span) :
    q * (y-x) < span := by
  have upper : q*y/span < q*x/span + 1 := by omega
  have step := (Nat.div_lt_iff_lt_mul pos).mp upper
  rw [Nat.add_mul, Nat.one_mul] at step
  have bound := Nat.div_mul_le_self (q*x) span
  rw [Nat.mul_sub]
  omega

/-- Charge copies by the last ancestor alone among gates with a later NOT. -/
theorem copyWindow (j i d : ℕ) (fresh : j - (d+1) < i) (read : i < j+d) :
    i+1 ≤ j+d ∧ j+d ≤ i+2*d := by omega

#print axioms missing
#print axioms extra
#print axioms sameHistory
#print axioms copyWindow
end RecodeReview
