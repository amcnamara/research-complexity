import Std

/- Positions, storage labels, and seed coordinates have natural-number names.
   A certificate may discard units as large as whole chunks. -/
namespace LayoutCover

abbrev Edge := Nat × Nat

def Fit (block : Nat → Nat) (actual word : Nat → Bool) (bad : List Nat) : Prop :=
  ∀ i, block i ∉ bad → word i = actual i

def Legal (block cell : Nat → Nat) (actual : Nat → Bool) : List Edge → Prop
  | [] => True
  | (i,j) :: es =>
    cell i = cell j ∧ actual i ≠ actual j ∧
    (∀ p ∈ es, block p.1 ≠ block i ∧ block p.2 ≠ block i ∧
                block p.1 ≠ block j ∧ block p.2 ≠ block j) ∧ Legal block cell actual es

variable {block cell : Nat → Nat} {actual seed : Nat → Bool}

theorem matching_bound (es : List Edge) (ok : Legal block cell actual es)
    (bad : List Nat) (fit : Fit block actual (seed ∘ cell) bad) :
    es.length ≤ bad.length := by
  suffices allCovers : ∀ (l : List Edge) (cover : List Nat), Legal block cell actual l →
      (∀ p ∈ l, block p.1 ∈ cover ∨ block p.2 ∈ cover) → l.length ≤ cover.length by
    apply allCovers es bad ok
    have conflict : ∀ (l : List Edge), Legal block cell actual l →
        ∀ p ∈ l, cell p.1 = cell p.2 ∧ actual p.1 ≠ actual p.2 := by
      intro l
      induction l with
      | nil => simp
      | cons e l ih =>
        obtain ⟨i, j⟩ := e
        rintro ⟨eq, dif, _, rest⟩ p hp
        rcases List.mem_cons.mp hp with rfl | h
        · exact ⟨eq, dif⟩
        · exact ih rest _ h
    intro p hp
    obtain ⟨eq, dif⟩ := conflict es ok p hp
    by_cases hi : block p.1 ∈ bad
    · exact Or.inl hi
    right
    apply Classical.byContradiction
    intro hj
    apply dif
    rw [← fit _ hi, ← fit _ hj]
    simp [eq]
  intro l
  induction l with
  | nil => simp
  | cons e l ih =>
    obtain ⟨i, j⟩ := e
    rintro cover ⟨_, _, fresh, rest⟩ hits
    have step : ∀ b, b ∈ cover →
        (∀ p ∈ l, block p.1 ≠ b ∧ block p.2 ≠ b) → l.length + 1 ≤ cover.length := by
      intro b hb avoid
      have bound : l.length ≤ (cover.erase b).length := by
        apply ih _ rest
        intro p hp
        obtain ⟨f, g⟩ := avoid p hp
        rw [List.mem_erase_of_ne f, List.mem_erase_of_ne g]
        exact hits p (by simp [hp])
      have pos := List.length_pos_of_mem hb
      rw [List.length_erase_of_mem hb] at bound
      omega
    rcases hits (i,j) (by simp) with h|h
    · exact step _ h fun p hp => ⟨(fresh p hp).1, (fresh p hp).2.1⟩
    · exact step _ h fun p hp => (fresh p hp).2.2

def Clean (seen : Nat → Prop) (block cell : Nat → Nat)
    (actual : Nat → Bool) (out : List Nat) : Prop :=
  ∀ i j, seen i → seen j → block i ∉ out → block j ∉ out →
    cell i = cell j → actual i = actual j

theorem completion (seen : Nat → Prop) (out : List Nat) :
    Clean seen block cell actual out ↔
    ∃ s : Nat → Bool, ∀ i, seen i → block i ∉ out → s (cell i) = actual i := by
  classical
  constructor
  · intro h
    let wants (c : Nat) := ∃ i, seen i ∧ block i ∉ out ∧ cell i = c ∧ actual i = true
    refine ⟨fun c => decide (wants c), ?_⟩
    intro i hi good
    cases e : actual i with
    | true => exact decide_eq_true ⟨i, hi, good, rfl, e⟩
    | false =>
      apply decide_eq_false
      rintro ⟨j, hj, gj, eq, one⟩
      have same := h j i hj hi gj good eq
      simp [one, e] at same
  · rintro ⟨s, hs⟩ i j hi hj gi gj eq
    rw [← hs i hi gi, ← hs j hj gj, eq]

theorem recover (seen : Nat → Prop) (out : List Nat) (raw : Nat → Bool)
    (normal : ∀ i, seen i → block i ∉ out → seed (cell i) = actual i)
    (literal : ∀ i, seen i → block i ∈ out → raw i = actual i) :
    ∀ i, seen i → (if block i ∈ out then raw i else seed (cell i)) = actual i := by
  intro i hi
  split
  · exact literal i hi ‹_›
  · exact normal i hi ‹_›

theorem unique_word (left right : Nat → Bool) (a b : List Nat) (gap : Nat)
    (sep : ∀ i, left i ≠ right i → ∀ l : List Nat, l.length < gap →
      ∃ j, block j ∉ l ∧ left j ≠ right j)
    (small : a.length + b.length < gap)
    (lf : Fit block actual left a) (rf : Fit block actual right b) :
    ∀ i, left i = right i := by
  intro i
  apply Classical.byContradiction
  intro neq
  obtain ⟨j, outside, diff⟩ := sep i neq (a ++ b) (by simpa using small)
  simp at outside
  exact diff ((lf j outside.1).trans (rf j outside.2).symm)

#print axioms matching_bound
#print axioms completion
#print axioms recover
#print axioms unique_word

end LayoutCover
