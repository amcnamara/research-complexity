import Std

namespace Cover.Replay

variable {I : Type}
abbrev Clause (I : Type) := List (I × Bool)
abbrev Word (I : Type) := I → Bool

def sat (y : Word I) (c : Clause I) : Bool :=
  c.any fun a => y a.1 == a.2

def firstFalse (y : Word I) : List (Clause I) → Option (Clause I)
  | [] => none
  | c :: cs => if sat y c then firstFalse y cs else some c

theorem first (y : Word I) (before after : List (Clause I)) (c : Clause I)
    (h : ∀ d ∈ before, sat y d = true) (bad : sat y c = false) :
    firstFalse y (before ++ c :: after) = some c := by
  induction before with
  | nil => simp [firstFalse, bad]
  | cons a as ih =>
    have ha := h a (by simp)
    have hs : ∀ d ∈ as, sat y d = true := fun d hd => h d (by simp [hd])
    simp [firstFalse, ha, ih hs]

/-- Known values are exterior bits or answers from earlier blocks.
    The other literals in the selected clause have been falsified. -/
structure Block (y ans : Word I) (known : I → Prop)
    (before : List (Clause I)) (c : Clause I) : Prop where
  agree : ∀ i, known i → y i = ans i
  earlier : ∀ d ∈ before, ∃ a ∈ d, known a.1 ∧ ans a.1 = a.2
  selected : ∀ a ∈ c, known a.1 → ans a.1 ≠ a.2
  rewritten : ∀ a ∈ c, ¬known a.1 → y a.1 ≠ a.2

theorem choose {y ans : Word I} {known : I → Prop}
    {before : List (Clause I)} {c : Clause I}
    (h : Block y ans known before c) (after : List (Clause I)) :
    firstFalse y (before ++ c :: after) = some c := by
  apply first
  · intro d hd
    obtain ⟨a, ha, hk, he⟩ := h.earlier d hd
    exact List.any_eq_true.mpr ⟨a, ha, by simp [h.agree _ hk, he]⟩
  · cases e : sat y c with
    | false => rfl
    | true =>
      obtain ⟨a, ha, hit⟩ := List.any_eq_true.mp e
      have he : y a.1 = a.2 := by simpa using hit
      by_cases hk : known a.1
      · rw [h.agree _ hk] at he
        exact False.elim (h.selected _ ha hk he)
      · exact False.elim (h.rewritten _ ha hk he)

structure Slot where
  sign : Bool
  ordinal : Nat
  answer : Bool
  old : Bool

abbrev Query (I : Type) := I × Slot

variable [DecidableEq I]

def patch (y : Word I) (qs : List (Query I)) (bit : Slot → Bool) : Word I :=
  qs.foldl (fun z a i => if i = a.1 then bit a.2 else z i) y

variable (column : Clause I → Bool → Nat → I)

def readBlock (c : Clause I) (b : List Slot) : List (Query I) :=
  b.map fun e => (column c e.sign e.ordinal, e)

/-- Valid codes only use ordinals present in their sign class. A total
    lookup suffices so that malformed codes need no special convention. -/
def replay (F : List (Clause I)) (y : Word I) :
    List (List Slot) → List (Query I)
  | [] => []
  | b :: bs =>
    match firstFalse y F with
    | none => []
    | some c =>
      let qs := readBlock column c b
      qs ++ replay F (patch y qs Slot.answer) bs

inductive Trace (F : List (Clause I)) :
    Word I → List (List Slot) → List (Query I) → Prop where
  | done (y) : Trace F y [] []
  | step {y ans known before c after b bs rest}
      (split : F = before ++ c :: after)
      (ok : Block y ans known before c)
      (tail : Trace F (patch y (readBlock column c b) Slot.answer) bs rest) :
      Trace F y (b :: bs) (readBlock column c b ++ rest)

theorem recover {F : List (Clause I)} {y : Word I} {bs : List (List Slot)}
    {qs : List (Query I)} (h : Trace column F y bs qs) :
    replay column F y bs = qs := by
  induction h with
  | done => rfl
  | @step y ans known before c after b bs rest split ok _ ih =>
    have e := choose ok after
    rw [← split] at e
    simp [replay, e, ih]

theorem unique {F : List (Clause I)} {y : Word I} {bs : List (List Slot)}
    {q r : List (Query I)} {x z : Word I}
    (h : Trace column F y bs q) (g : Trace column F y bs r)
    (old : x = patch y q Slot.old) (old' : z = patch y r Slot.old) :
    q = r ∧ x = z := by
  have eq := (recover column h).symm.trans (recover column g)
  exact ⟨eq, by rw [old, old', eq]⟩

#print axioms choose
#print axioms recover
#print axioms unique
end Cover.Replay
