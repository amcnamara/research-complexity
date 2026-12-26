import Std.Tactic

/- One position can pin a control, a datum, or both. Mark the union
   of their positions. The reduction honors both pins there. -/
namespace SkipPositions

abbrev Bits := List Bool
def ones (a : Bits) := a.countP id

def leBits : Bits → Bits → Prop
  | [], [] => True
  | a :: s, b :: t => (a = true → b = true) ∧ leBits s t
  | _, _ => False

theorem extend (s : Bits) (k : Nat) (lo : ones s ≤ k) (hi : k ≤ s.length) :
    ∃ t, leBits s t ∧ t.length = s.length ∧ ones t = k := by
  induction s generalizing k with
  | nil =>
    simp only [List.length_nil, Nat.le_zero] at hi
    subst k
    exact ⟨[], trivial, rfl, rfl⟩
  | cons a s ih =>
    simp only [List.length_cons] at hi
    simp only [ones, List.countP_cons, id_eq] at lo
    by_cases full : k = s.length + 1
    · obtain ⟨t, ht, len, cnt⟩ := ih s.length (List.countP_le_length) (by omega)
      refine ⟨true :: t, ⟨fun _ => rfl, ht⟩, by simp [len], ?_⟩
      simp [ones, List.countP_cons, full] at cnt ⊢
      exact cnt
    · cases a with
      | false =>
        simp at lo
        obtain ⟨t, ht, len, cnt⟩ := ih k lo (by omega)
        exact ⟨false :: t, ⟨fun h => h, ht⟩, by simp [len],
          by simpa [ones, List.countP_cons] using cnt⟩
      | true =>
        simp at lo
        obtain ⟨t, ht, len, cnt⟩ := ih (k-1) (by unfold ones; omega) (by omega)
        refine ⟨true :: t, ⟨fun _ => rfl, ht⟩, by simp [len], ?_⟩
        simp [ones, List.countP_cons] at cnt ⊢
        omega

theorem rigid (s t : Bits) (le : leBits s t) :
    s = t ∨ ones s < ones t := by
  induction s generalizing t with
  | nil =>
    cases t with
    | nil => exact Or.inl rfl
    | cons _ _ => contradiction
  | cons a s ih =>
    cases t with
    | nil => contradiction
    | cons b t =>
      obtain ⟨head, tail⟩ := le
      have h := ih t tail
      cases a <;> cases b <;>
        simp [ones, List.countP_cons] at head h ⊢
      · exact h
      · rcases h with e | lt
        · subst s
          omega
        · omega
      · exact h

def readData : Bits → Bits → Bits
  | true :: s, _ :: d => readData s d
  | false :: s, b :: d => b :: readData s d
  | _, _ => []

def writeData : Bits → Bits → Bits
  | [], _ => []
  | true :: s, z => true :: writeData s z
  | false :: s, b :: z => b :: writeData s z
  | false :: s, [] => false :: writeData s []

theorem load (s z : Bits) (len : z.length + ones s = s.length) :
    readData s (writeData s z) = z := by
  induction s generalizing z with
  | nil =>
    cases z <;> simp_all [ones, readData, writeData]
  | cons a s ih =>
    cases a with
    | true =>
      simp only [writeData, readData]
      apply ih
      simp [ones, List.countP_cons] at len ⊢
      omega
    | false =>
      cases z with
      | nil =>
        have lt : ones s ≤ s.length := List.countP_le_length
        simp [ones, List.countP_cons] at len lt
        omega
      | cons b z =>
        simp only [writeData, readData]
        rw [ih z]
        simp [ones, List.countP_cons] at len ⊢
        omega

theorem respect (pins s z : Bits) (ok : leBits pins s) :
    leBits pins (writeData s z) := by
  induction s generalizing pins z with
  | nil => cases pins <;> exact ok
  | cons a s ih =>
    cases pins with
    | nil => contradiction
    | cons b pins =>
      obtain ⟨head, tail⟩ := ok
      cases a with
      | true => exact ⟨fun _ => rfl, ih pins z tail⟩
      | false =>
        cases z with
        | nil => exact ⟨head, ih pins [] tail⟩
        | cons y z => exact ⟨fun h => Bool.false_ne_true (head h) |>.elim, ih pins z tail⟩

def test (f : Bits → Prop) (m : Nat) (c d : Bits) : Prop :=
  ∃ s, leBits s c ∧ ones s = m ∧ f (readData s d)

theorem highPins (f : Bits → Prop) (m : Nat) (pins : Bits)
    (len : pins.length = 2*m) (few : ones pins ≤ m) :
    ∃ c, leBits pins c ∧ c.length = 2*m ∧ ones c = m ∧
      ∀ z : Bits, z.length = m → leBits pins (writeData c z) ∧
        (test f m c (writeData c z) ↔ f z) := by
  obtain ⟨c, ok, size, count⟩ := extend pins m few (by omega)
  refine ⟨c, ok, by omega, count, ?_⟩
  intro z hz
  have eq := load c z (by omega)
  refine ⟨respect pins c z ok, ?_, ?_⟩
  · rintro ⟨s, sub, same, yes⟩
    have e : s = c := (rigid _ _ sub).resolve_right (by omega)
    rwa [e, eq] at yes
  · intro yes
    have refl : leBits c c := by
      suffices ∀ l, leBits l l from this c
      intro l
      induction l with
      | nil => trivial
      | cons _ _ ih => exact ⟨fun h => h, ih⟩
    exact ⟨c, refl, count, by rwa [eq]⟩

#print axioms highPins
end SkipPositions
