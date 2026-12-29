import Slots

/- Once clock, controls and padding are forced, use time and payload as
   coordinates. The data words have zero-based indices. -/
namespace PrivateWiring
variable {I : Type}

abbrev Data (I : Type) := Nat → I → Bool
abbrev V (I : Type) := Nat × Payload (I × Bool)

def src : V I := (0, pack off)
def boundary (j : Nat) : V I := (2*j+1, pack off)
def middle (X : Data I) (j : Nat) : V I := (2*j+2, pack (lit (X j)))

def hit (p : Nat) (X Y : Data I) : Nat → Prop
  | 0 => True
  | j+1 => j < p ∧ X j = Y j

def tests (p : Nat) (X Y : Data I) (v u : V I) : Prop :=
  (v.1 = 0 ∧ u.1 = 1 ∧ edge off off off off v.2 u.2) ∨
  ∃ j, j < p ∧
    ((v.1 = 2*j+1 ∧ u.1 = 2*j+2 ∧ edge (lit (X j)) off (opp (Y j)) off v.2 u.2) ∨
     (v.1 = 2*j+2 ∧ u.1 = 2*(j+1)+1 ∧ edge off (opp (X j)) off (lit (Y j)) v.2 u.2))

def arrows (p : Nat) (X Y : Data I) (v u : V I) : Prop :=
  (v = src ∧ u = boundary 0) ∨
  ∃ j, hit p X Y (j+1) ∧
    ((v = boundary j ∧ u = middle X j) ∨ (v = middle X j ∧ u = boundary (j+1)))

variable {p j : Nat} {X Y : Data I} {v u : V I}

theorem unmasked (s t : Payload I) :
    edge off off off off s t ↔ s = pack off ∧ t = pack off := by
  simp [payload, off]

theorem segments : tests p X Y v u ↔ arrows p X Y v u := by
  simp only [tests, arrows, unmasked, outward, returning, hit,
    src, boundary, middle, Prod.ext_iff, Nat.mul_zero, Nat.zero_add]
  apply or_congr
  · exact ⟨fun ⟨a,b,c,d⟩ => ⟨⟨a,c⟩,b,d⟩, fun ⟨⟨a,c⟩,b,d⟩ => ⟨a,b,c,d⟩⟩
  · apply exists_congr
    intro i
    constructor
    · rintro ⟨hi, ⟨a,b,e,c,d⟩ | ⟨a,b,e,c,d⟩⟩
      · exact ⟨⟨hi,e⟩, .inl ⟨⟨a,c⟩,b,d⟩⟩
      · exact ⟨⟨hi,e⟩, .inr ⟨⟨a,c⟩,b,d⟩⟩
    · rintro ⟨⟨hi,e⟩, ⟨⟨a,c⟩,b,d⟩ | ⟨⟨a,c⟩,b,d⟩⟩
      · exact ⟨hi, .inl ⟨a,b,e,c,d⟩⟩
      · exact ⟨hi, .inr ⟨a,b,e,c,d⟩⟩

def incoming (p : Nat) (X Y : Data I) (v : V I) := ∃ a, tests p X Y a v
def outgoing (p : Nat) (X Y : Data I) (v : V I) := ∃ b, tests p X Y v b
def other (p : Nat) (X Y : Data I) (v : V I) :=
  v ≠ src ∧ ¬ (incoming p X Y v ↔ outgoing p X Y v)

theorem index_eq {i j : Nat} (e : (boundary i : V I) = boundary j) : i = j := by
  have h := congrArg Prod.fst e
  simp only [boundary] at h
  omega

theorem distinct {i j : Nat} (X : Data I) : boundary i ≠ middle X j := by
  intro e
  have h := congrArg Prod.fst e
  simp only [boundary, middle] at h
  omega

theorem nonsource {i : Nat} : (boundary i : V I) ≠ src := by
  intro e
  have h := congrArg Prod.fst e
  simp only [boundary, src] at h
  omega

theorem into : incoming p X Y (boundary j) ↔ hit p X Y j := by
  constructor
  · rintro ⟨a, e⟩
    rcases segments.mp e with ⟨_, h⟩ | ⟨i, yes, ⟨_, h⟩ | ⟨_, h⟩⟩
    · rw [index_eq h]
      exact True.intro
    · exact (distinct X h).elim
    · rw [index_eq h]
      exact yes
  · intro yes
    cases j with
    | zero => exact ⟨src, segments.mpr (.inl ⟨rfl, rfl⟩)⟩
    | succ i => exact ⟨middle X i, segments.mpr (.inr ⟨i, yes, .inr ⟨rfl, rfl⟩⟩)⟩

theorem from_boundary : outgoing p X Y (boundary j) ↔ hit p X Y (j+1) := by
  constructor
  · rintro ⟨b, e⟩
    rcases segments.mp e with ⟨h, _⟩ | ⟨i, yes, ⟨h, _⟩ | ⟨h, _⟩⟩
    · exact (nonsource h).elim
    · rw [index_eq h]
      exact yes
    · exact (distinct X h).elim
  · exact fun yes => ⟨middle X j, segments.mpr (.inr ⟨j, yes, .inl ⟨rfl, rfl⟩⟩)⟩

theorem internal (yes : hit p X Y (j+1)) :
    incoming p X Y (middle X j) ∧ outgoing p X Y (middle X j) :=
  ⟨⟨boundary j, segments.mpr (.inr ⟨j, yes, .inl ⟨rfl, rfl⟩⟩)⟩,
   ⟨boundary (j+1), segments.mpr (.inr ⟨j, yes, .inr ⟨rfl, rfl⟩⟩)⟩⟩

theorem position (e : other p X Y v) : ∃ i, v = boundary i := by
  obtain ⟨nz, flip⟩ := e
  have bad (i : Nat) (yes : hit p X Y (i+1)) (eq : v = middle X i) : False := by
    subst v
    exact flip (iff_of_true (internal yes).1 (internal yes).2)
  by_cases hi : incoming p X Y v
  · obtain ⟨a, ha⟩ := hi
    rcases segments.mp ha with ⟨_, h⟩ | ⟨i, yes, ⟨_, h⟩ | ⟨_, h⟩⟩
    · exact ⟨0, h⟩
    · exact (bad i yes h).elim
    · exact ⟨i+1, h⟩
  · have ho : outgoing p X Y v := by
      apply Classical.byContradiction
      intro no
      exact flip (iff_of_false hi no)
    obtain ⟨a, ha⟩ := ho
    rcases segments.mp ha with ⟨h, _⟩ | ⟨i, yes, ⟨h, _⟩ | ⟨h, _⟩⟩
    · exact (nz h).elim
    · exact ⟨i, h⟩
    · exact (bad i yes h).elim

theorem changes : other p X Y v ↔
    ∃ j, v = boundary j ∧ ¬ (hit p X Y j ↔ hit p X Y (j+1)) := by
  constructor
  · intro e
    obtain ⟨i, rfl⟩ := position e
    exact ⟨i, rfl, by rw [← into, ← from_boundary]; exact e.2⟩
  · rintro ⟨i, rfl, h⟩
    exact ⟨nonsource, by rw [into, from_boundary]; exact h⟩

theorem unique {t : Nat} (bound : t ≤ p) (agreeing : ∀ i, i < p → (X i = Y i ↔ i < t)) :
    other p X Y v ↔ v = boundary t := by
  have law (j) : hit p X Y j ↔ j ≤ t := by
    cases j with
    | zero => exact iff_of_true True.intro (Nat.zero_le t)
    | succ i =>
      rw [hit]
      constructor
      · exact fun ⟨hi, h⟩ => (agreeing i hi).mp h
      · intro h
        have hi : i < p := by omega
        exact ⟨hi, (agreeing i hi).mpr h⟩
  rw [changes]
  constructor
  · rintro ⟨j, rfl, ne⟩
    rw [law, law] at ne
    rw [show j = t by omega]
  · intro hv
    exact ⟨t, hv, by rw [law, law]; omega⟩

#print axioms segments
#print axioms changes
#print axioms unique
end PrivateWiring
