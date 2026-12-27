import Std

/- A support is a predicate on labels. Row and column types may have
   many different occurrences or proofs with the very same support. -/
namespace MissCheck

abbrev Supp (I : Type) := I → Prop
variable {I Y P R C : Type}

def below (x y : Supp I) : Prop := ∀ i, x i → y i
def merge (x y : Supp I) : Supp I := fun i => x i ∨ y i
def bad (bank : Y → Supp I) (x : Supp I) : Prop := ¬∃ y, below x (bank y)
def inc (f : Supp I → Prop) : Prop := ∀ x y, below x y → f x → f y

def rows (inside : R → Supp I) : Option I → R → Prop
  | none, _ => True
  | some i, r => inside r i

def cols (bank : Y → Supp I) (outside : C → Supp I) : Option I → C → Prop
  | none, c => bad bank (outside c)
  | some i, c => ∀ y, below (outside c) (bank y) → ¬ bank y i

-- Exact cover by one unrestricted row set plus one row set per label.
-- The same row sets work for all occurrences, including both AND sides.
theorem rectangles (bank : Y → Supp I) (inside : R → Supp I)
    (outside : C → Supp I)
    (unique : ∀ c y z, below (outside c) (bank y) → below (outside c) (bank z) → y = z)
    (r : R) (c : C) :
    bad bank (merge (inside r) (outside c)) ↔
    ∃ tag : Option I, rows inside tag r ∧ cols bank outside tag c := by
  classical
  constructor
  · intro reject
    by_cases fits : ∃ y, below (outside c) (bank y)
    · obtain ⟨y,hy⟩ := fits
      have escape : ∃ i, inside r i ∧ ¬bank y i := by
        apply Classical.byContradiction
        intro noneOut
        apply reject
        refine ⟨y, ?_⟩
        intro i h
        rcases h with hi | ho
        · exact Classical.byContradiction (fun no => noneOut ⟨i,hi,no⟩)
        · exact hy i ho
      obtain ⟨i,hr,miss⟩ := escape
      refine ⟨some i,hr,?_⟩
      intro z hz
      rw [unique c z y hz hy]
      exact miss
    · exact ⟨none, trivial, fits⟩
  · rintro ⟨tag,hr,hc⟩ ⟨y,hy⟩
    have out : below (outside c) (bank y) := fun i a => hy i (Or.inr a)
    cases tag with
    | none => exact hc ⟨y,out⟩
    | some i => exact hc y out (hy i (Or.inl hr))

-- The outside support contains a whole sibling proof. A larger
-- outside can remove a candidate but cannot create an additional one.
theorem intact (bank : Y → Supp I) (supp : P → Supp I) (outside : C → Supp I)
    (uniq : ∀ p y z, below (supp p) (bank y) → below (supp p) (bank z) → y = z)
    (sibling : ∀ c, ∃ p, below (supp p) (outside c)) :
    ∀ c y z, below (outside c) (bank y) → below (outside c) (bank z) → y = z := by
  intro c y z hy hz
  obtain ⟨p,h⟩ := sibling c
  exact uniq p y z (fun i v => hy i (h i v)) (fun i v => hz i (h i v))

def enabled (bank : Y → Supp I) (supp : P → Supp I) (x : Supp I) : Prop :=
  ∃ a b, below (merge (supp a) (supp b)) x ∧ bad bank (merge (supp a) (supp b))

-- Independent sibling choices also permit the identical choice twice.
theorem missed (bank : Y → Supp I) (supp : P → Supp I)
    (f H : Supp I → Prop) (mono : inc f) (guard : inc H)
    (producer : ∀ x, (f x ∨ H x) ↔ ∃ p, below (supp p) x)
    (safe : ∀ x, H x → bad bank x → f x)
    (must : ∀ x, f x → ¬H x → bad bank x) (x : Supp I) :
    ((f x ∧ H x) ∨ enabled bank supp x) ↔ f x := by
  constructor
  · rintro (h | ⟨a,b,h,accepted⟩)
    · exact h.1
    · have fires := (producer (merge (supp a) (supp b))).mpr ⟨a,fun _ v => Or.inl v⟩
      exact mono _ _ h (fires.elim id (fun high => safe _ high accepted))
  · intro trueAt
    by_cases high : H x
    · exact Or.inl ⟨trueAt,high⟩
    obtain ⟨a,h⟩ := (producer x).mp (Or.inl trueAt)
    have low : ¬H (supp a) := fun h' => high (guard _ _ h h')
    have yes := ((producer (supp a)).mpr ⟨a,fun _ v => v⟩).resolve_right low
    refine Or.inr ⟨a,a,fun _ v => h _ (v.elim id id),?_⟩
    rintro ⟨y,fit⟩
    exact must _ yes low ⟨y,fun i hi => fit i (Or.inl hi)⟩

-- Pad by OR. The old threshold persists and agrees when no new bit is set.
theorem pad (f H extra full J : Prop)
    (up : H → full) (clean : ¬extra → (full ↔ H))
    (base : ((f ∧ H) ∨ J) ↔ f) :
    ((f ∨ H) ∨ extra ↔ (f ∨ extra) ∨ full) ∧
    ((f ∧ H) ∨ (extra ∧ full) ↔ (f ∨ extra) ∧ full) ∧
    (((f ∨ extra) ∧ full) ∨ (J ∨ extra) ↔ f ∨ extra) := by
  by_cases added : extra
  · simp [added]
    exact fun _ h => up h
  · simp [added, clean added, base]

#print axioms rectangles
#print axioms intact
#print axioms missed
#print axioms pad
end MissCheck
