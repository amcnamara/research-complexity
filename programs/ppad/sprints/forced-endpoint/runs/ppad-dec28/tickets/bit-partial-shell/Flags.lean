import Std

/- Mutuality of the two flag rules, for a fixed enabled tag arrow.
   Lists store the low flag first. "down" uses an all-one reference. -/
namespace ShellFlags

def val : List Bool → Nat
  | [] => 0
  | c :: xs => c.toNat + 2 * val xs

def clean (p : List Bool) := ∀ x ∈ p, x = false

def filled (down : Bool) (p : List Bool) := p.map fun _ => down
def fail (down : Bool) (p : List Bool) := p.map fun x => down ^^ x

theorem ordered (down : Bool) (p : List Bool) :
    (clean p → fail down p = filled down p) ∧
    (¬ clean p →
      if down then val (fail down p) < val (filled down p)
      else val (filled down p) < val (fail down p)) := by
  induction p with
  | nil => simp [clean, fail, filled]
  | cons a p ih =>
    have hc : clean (a :: p) ↔ a = false ∧ clean p := by simp [clean]
    rw [hc, show fail down (a :: p) = (down ^^ a) :: fail down p from rfl,
        show filled down (a :: p) = down :: filled down p from rfl]
    by_cases h : clean p
    · rw [ih.1 h]
      cases down <;> cases a <;> simp [h, val]
    · have lt := ih.2 h
      cases down <;> cases a <;> simp [h, val] at lt ⊢ <;> omega

def link (down move : Bool) (p z z' : List Bool) :=
  z' = fail down p ∧ z = (if move then filled down p else z')

theorem gate (down : Bool) (p z z' : List Bool) :
    link down false p z z' ∧ (z = filled down p ∨ z' = filled down p) ↔
    clean p ∧ z = filled down p ∧ z' = filled down p := by
  have iff : fail down p = filled down p ↔ clean p := by
    refine ⟨?_, (ordered down p).1⟩
    intro eq
    apply Classical.byContradiction
    intro h
    have lt := (ordered down p).2 h
    rw [eq] at lt
    cases down <;> simp at lt
  simp only [link, Bool.false_eq_true, ↓reduceIte]
  constructor
  · rintro ⟨⟨rfl, rfl⟩, h⟩
    have same := h.elim id id
    exact ⟨iff.mp same, same, same⟩
  · rintro ⟨good, rfl, rfl⟩
    exact ⟨⟨(iff.mpr good).symm, rfl⟩, Or.inl rfl⟩

/-- The moving edge cannot acquire a second local endpoint on failure.
    This includes motion in the reversed proposal pair. -/
theorem moving (down : Bool) (p z z' : List Bool) {tag : Nat} (ht : tag < 8)
    (h : link down true p z z') :
    z = filled down p ∧
    (clean p → z' = z) ∧
    (¬ clean p →
        if down then 8 * val z' + tag < 8 * val z + 3
        else 8 * val z + 5 < 8 * val z' + tag) := by
  simp only [link, ↓reduceIte] at h
  obtain ⟨rfl, rfl⟩ := h
  refine ⟨rfl, (ordered down p).1, ?_⟩
  intro bad
  have lt := (ordered down p).2 bad
  split at lt <;> split <;> first | contradiction | omega

/-- Both axes preserve every data bit above the tag even at the
    most distant displacements. 'off' is the signed offset plus 9. -/
theorem buffered (base shift off : Nat) (h : shift ≤ 16) (u : off ≤ 18) :
    (16 * (8 * base + 4) + shift + off - 9) / 128 = base := by
  omega

#print axioms ordered
#print axioms gate
#print axioms moving
#print axioms buffered
end ShellFlags
