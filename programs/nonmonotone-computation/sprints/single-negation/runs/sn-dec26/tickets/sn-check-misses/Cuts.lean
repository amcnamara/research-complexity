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

-- Checked after reading the restriction step of the assigned proof.
namespace MissCheck
section FixedInputs
variable {I J Y P R C : Type}

-- I indexes surviving labels, J the original ones. Fixed zeros do not occur.
def restore (one : Supp J) (label : I → J) (s : Supp I) : Supp J :=
  fun j => one j ∨ ∃ i, label i = j ∧ s i

def remaining (one : Supp J) (label : I → J) (bank : Y → Supp J) :
    {y : Y // below one (bank y)} → Supp I :=
  fun y i => bank y.val (label i)

theorem restoreMono (one : Supp J) (label : I → J) (s t : Supp I) (le : below s t) :
    below (restore one label s) (restore one label t) := by
  rintro j (h | ⟨i,e,hs⟩)
  · exact Or.inl h
  · exact Or.inr ⟨i,e,le i hs⟩

theorem oldFit (one : Supp J) (label : I → J) (bank : Y → Supp J)
    (s : Supp I) (y : {y : Y // below one (bank y)}) :
    below s (remaining one label bank y) ↔ below (restore one label s) (bank y.val) := by
  constructor
  · rintro h j (a | ⟨i,rfl,b⟩)
    · exact y.property j a
    · exact h i b
  · intro h i a
    exact h _ (Or.inr ⟨i,rfl,a⟩)

theorem restored (one : Supp J) (label : I → J) (bank : Y → Supp J)
    (s : Supp I) :
    bad bank (restore one label s) ↔ bad (remaining one label bank) s := by
  constructor
  · rintro reject ⟨y,h⟩
    exact reject ⟨y.val, (oldFit one label bank s y).mp h⟩
  · rintro reject ⟨y,h⟩
    let z : {y : Y // below one (bank y)} := ⟨y, fun j a => h j (Or.inl a)⟩
    exact reject ⟨z, (oldFit one label bank s z).mpr h⟩

-- Even if the actual proof leaves never mention a fixed one, use it in
-- every column. The only row tests are over surviving labels.
theorem pinCover (one : Supp J) (label : I → J) (bank : Y → Supp J)
    (supp : P → Supp I) (inside : R → Supp I) (outside : C → Supp I)
    (uniq : ∀ p y z, below (restore one label (supp p)) (bank y) →
      below (restore one label (supp p)) (bank z) → y = z)
    (sibling : ∀ c, ∃ p, below (supp p) (outside c)) (r : R) (c : C) :
    bad bank (restore one label (merge (inside r) (outside c))) ↔
      ∃ t : Option I, rows inside t r ∧ cols (remaining one label bank) outside t c := by
  rw [restored]
  apply rectangles
  refine intact _ supp _ ?_ sibling
  intro p y z a b
  exact Subtype.ext (uniq p _ _ ((oldFit one label bank _ y).mp a)
    ((oldFit one label bank _ z).mp b))

theorem pinAnswer (one : Supp J) (label : I → J) (bank : Y → Supp J)
    (supp : P → Supp I) (f H : Supp J → Prop) (mono : inc f) (guard : inc H)
    (producer : ∀ x, (f (restore one label x) ∨ H (restore one label x)) ↔
      ∃ p, below (supp p) x)
    (safe : ∀ x, H x → bad bank x → f x)
    (must : ∀ x, f x → ¬H x → bad bank x) (x : Supp I) :
    ((f (restore one label x) ∧ H (restore one label x)) ∨
      (∃ a b, below (merge (supp a) (supp b)) x ∧
        bad bank (restore one label (merge (supp a) (supp b))))) ↔
      f (restore one label x) := by
  simp only [restored]
  exact missed (remaining one label bank) supp
    (fun s => f (restore one label s)) (fun s => H (restore one label s))
    (fun s t le => mono _ _ (restoreMono one label s t le))
    (fun s t le => guard _ _ (restoreMono one label s t le)) producer
    (fun s h a => safe _ h ((restored one label bank s).mpr a))
    (fun s h low => (restored one label bank s).mp (must _ h low)) x

#print axioms pinCover
#print axioms pinAnswer
end FixedInputs
end MissCheck
