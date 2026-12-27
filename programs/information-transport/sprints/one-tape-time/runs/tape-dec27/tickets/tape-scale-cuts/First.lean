import Std

/- Single group of the oracle. Word coordinates are the actual tested
   positions of a block, after looking up the relevant seed entries. -/
namespace CutTest

abbrev Word (n : Nat) := Fin n → Bool

variable {n : Nat}

def First (x y : Word n) (j : Fin n) : Prop :=
  x j ≠ y j ∧ ∀ i, i < j → x i = y i

def Good (x y z : Word n) : Prop :=
  ∀ j, First x y j → First z y j → False

theorem symm (x y z : Word n) : Good x y z ↔ Good z y x :=
  ⟨fun h j b a => h j a b, fun h j a b => h j b a⟩

theorem first_ex {x y : Word n} (h : ¬∀ i, x i = y i) : ∃ j, First x y j := by
  have aux : ∀ k : Nat, ∀ j : Fin n, j.val = k → x j ≠ y j → ∃ i, First x y i := by
    intro k
    induction k using Nat.strongRecOn with
    | ind k ih =>
      intro j eq ne
      by_cases ready : ∀ i, i < j → x i = y i
      · exact ⟨j, ne, ready⟩
      · obtain ⟨i, h'⟩ := Classical.not_forall.mp ready
        have lt : i < j := Classical.byContradiction (fun bad => h' (fun l => False.elim (bad l)))
        have miss : x i ≠ y i := fun yes => h' (fun _ => yes)
        exact ih i.val (eq ▸ (show i.val < j.val from lt)) i rfl miss
  obtain ⟨j, ne⟩ := Classical.not_forall.mp h
  exact aux j.val j rfl ne

theorem unique {x y : Word n} {i j : Fin n} (a : First x y i) (b : First x y j) :
    i = j := by
  rcases Nat.lt_trichotomy i.val j.val with h | h | h
  · exact False.elim (a.1 (b.2 i h))
  · exact Fin.ext h
  · exact False.elim (b.1 (a.2 j h))

/-- The local relation becomes exact equality on the actual readback. -/
theorem diagonal (x y : Word n) : Good x y x ↔ ∀ i, x i = y i := by
  constructor
  · intro ok
    apply Classical.byContradiction
    intro h
    obtain ⟨j, a⟩ := first_ex h
    exact ok j a a
  · exact fun yes j a _ => a.1 (yes j)

/-- A short label for a passing group with y and one entire exterior on
    the same side. Earlier includes both the candidate j and witness i. -/
inductive Label (n : Nat)
  | clean
  | equal (j : Fin n) (v : Bool)
  | earlier (i j : Fin n) (v : Bool)

def Local (x y : Word n) : Label n → Prop
  | .clean => ∀ i, x i = y i
  | .equal j v => First x y j ∧ y j = v
  | .earlier i j v => First x y j ∧ i < j ∧ y i = v

def Probe : Label n → Option (Fin n × Bool)
  | .clean => none
  | .equal j v => some (j, v)
  | .earlier i _ v => some (i, !v)

def Answers (z : Word n) : Option (Fin n × Bool) → Prop
  | none => True
  | some (i, v) => z i = v

theorem cover (x y z : Word n) :
    Good x y z ↔ ∃ l, Local x y l ∧ Answers z (Probe l) := by
  constructor
  · intro ok
    by_cases clean : ∀ i, x i = y i
    · exact ⟨.clean, clean, trivial⟩
    obtain ⟨j, f⟩ := first_ex clean
    by_cases eq : z j = y j
    · exact ⟨.equal j (y j), ⟨f, rfl⟩, eq⟩
    have earlier : ¬∀ i, i < j → z i = y i := fun r => ok j f ⟨eq, r⟩
    obtain ⟨i, h⟩ := Classical.not_forall.mp earlier
    have lt : i < j := Classical.byContradiction (fun bad => h (fun l => False.elim (bad l)))
    have ne : z i ≠ y i := fun yes => h (fun _ => yes)
    exact ⟨.earlier i j (y i), ⟨f, lt, rfl⟩, Bool.eq_not_of_ne ne⟩
  · rintro ⟨l, a, b⟩ k f g
    cases l with
    | clean => exact f.1 (a k)
    | equal j v =>
      change First x y j ∧ y j = v at a
      change z j = v at b
      have e := unique a.1 f
      subst k
      exact g.1 (b.trans a.2.symm)
    | earlier i j v =>
      change First x y j ∧ i < j ∧ y i = v at a
      change z i = !v at b
      have e := unique a.1 f
      subst k
      exact (Bool.not_eq_not.mpr ((g.2 i a.2.1).trans a.2.2)) b

/-- The second exterior may be split. The ownership function is fixed by
    the cut. Each predicate below reads only the indicated side. -/
def Part (own : Word n) (side : Bool) (w : Word n) : Option (Fin n × Bool) → Prop
  | none => True
  | some (i, v) => own i = side → w i = v

theorem splitCover (x y here there own : Word n) :
    Good x y (fun i => if own i then here i else there i) ↔
      ∃ l, (Local x y l ∧ Part own true here (Probe l)) ∧ Part own false there (Probe l) := by
  rw [cover]
  apply exists_congr
  intro l
  cases Probe l with
  | none => simp [Answers, Part]
  | some pair =>
    obtain ⟨i, v⟩ := pair
    cases e : own i <;> simp [Answers, Part, e]

/-- A single common vector may be indexed arbitrarily, including repeats
    across and within groups. Group sizes may differ. -/
theorem allGroups {G Seed : Type} (size : G → Nat)
    (π : (b : G) → Fin (size b) → Seed) (V : Seed → Bool)
    (Y : (b : G) → Word (size b)) :
    (∀ b, Good (V ∘ π b) (Y b) (V ∘ π b)) ↔ ∀ b i, V (π b i) = Y b i :=
  ⟨fun h b => (diagonal _ _).mp (h b), fun h b => (diagonal _ _).mpr (h b)⟩

#print axioms diagonal
#print axioms cover
#print axioms splitCover
#print axioms allGroups

end CutTest
