/- A local degree contradiction in an eight-position window of the shortest
   path argument. E is adjacency in the union of the current walks, with a
   distinct private leaf for any missing third neighbour. A near pair can
   coincide. Repeated off-path neighbours have not been ruled out globally. -/

namespace PeelWindow

abbrev I := Fin 8

structure Strip (V : Type) where
  x : I → V
  y : I → V
  E : V → V → Prop
  sym : ∀ {u v}, E u v → E v u
  full : ∀ {v a b c z}, E v a → E v b → E v c → a ≠ b → a ≠ c → b ≠ c →
    E v z → z = a ∨ z = b ∨ z = c
  path : ∀ {i j}, i ≠ j → x i ≠ x j
  off : ∀ i j, x i ≠ y j
  attach : ∀ i, E (y i) (x i)
  separate : ∀ {i j : I}, i.val+3 ≤ j.val → y i ≠ y j
  distant : ∀ {i j : I}, i.val+4 ≤ j.val → ¬ E (y i) (y j)

variable {V : Type} (s : Strip V)

def Near (a b : V) := a = b ∨ s.E a b

/-- At a missing pair of consecutive path edges centered at j, put
    i = j-2, h = j-1 and k = j+2. The two flanking pairs give the two
    Near conditions. The third condition comes from the return on the
    edge just left of j, excluding a reversal and a shared three-step path. -/
def Gap (i h j k : I) : Prop :=
  Near s (s.y i) (s.y j) ∧ Near s (s.y j) (s.y k) ∧
    (s.y j = s.y h ∨ ∃ z, s.E (s.y j) z ∧ z ≠ s.x j ∧ z ≠ s.y i ∧ Near s z (s.y h))

theorem forced {i h j k : I}
    (span : i.val+4 ≤ k.val) (sep : h.val+3 ≤ k.val) (diff : h ≠ j)
    (missing : Gap s i h j k) :
    s.E (s.y j) (s.y k) ∧ s.E (s.y k) (s.y h) ∧ s.y h ≠ s.y j := by
  obtain ⟨left, right, endpath⟩ := missing
  have far := s.distant span
  have ne := s.separate (i := i) (j := k) (by omega)
  have L : s.E (s.y j) (s.y i) := by
    rcases left with a|a
    · rcases right with b|b
      · exact (ne (a.trans b)).elim
      · exact (far (a.symm ▸ b)).elim
    · exact s.sym a
  have R : s.E (s.y j) (s.y k) := by
    rcases right with b|b
    · exact (far (b ▸ s.sym L)).elim
    · exact b
  have sat := fun {z} => s.full (s.attach j) L R (s.off j i) (s.off j k) ne (z := z)
  have distinct : s.y h ≠ s.y j := by
    intro eq
    have a := s.attach h
    rw [eq] at a
    rcases sat a with bad|bad|bad
    · exact s.path diff bad
    · exact s.off h i bad
    · exact s.off h k bad
  refine ⟨R, ?_, distinct⟩
  rcases endpath with same|⟨z, adj, nz, no, last⟩
  · exact (distinct same.symm).elim
  rcases sat adj with bad|bad|good
  · exact (nz bad).elim
  · exact (no bad).elim
  rw [good] at last
  exact last.resolve_left (s.separate sep).symm

/-- Relative indices 2 and 5 are three places apart. If the pair at 2
    is missing, the pair at 5 either exists or is missing. Both require a
    fourth neighbour of a specific saturated vertex. -/
theorem impossible (left : Gap s 0 1 2 4)
    (right : Near s (s.y 4) (s.y 6) ∨ Gap s 3 4 5 7) : False := by
  obtain ⟨a, b, ne⟩ := forced s (by decide) (by decide) (by decide) left
  have sat := fun {z} =>
    s.full (s.attach 4) (s.sym a) b (s.off 4 2) (s.off 4 1) ne.symm (z := z)
  rcases right with (eq|adj)|gap
  · have edge := s.attach 6
    rw [← eq] at edge
    rcases sat edge with bad|bad|bad
    · exact s.path (by decide : (6:I) ≠ 4) bad
    · exact s.off 6 2 bad
    · exact s.off 6 1 bad
  · rcases sat adj with bad|bad|bad
    · exact s.off 4 6 bad.symm
    · exact s.separate (by decide : (2:I).val+3 ≤ (6:I).val) bad.symm
    · exact s.separate (by decide : (1:I).val+3 ≤ (6:I).val) bad.symm
  · have edge := (forced s (by decide) (by decide) (by decide) gap).2.1
    rcases sat (s.sym edge) with bad|bad|bad
    · exact s.off 4 7 bad.symm
    · exact s.separate (by decide : (2:I).val+3 ≤ (7:I).val) bad.symm
    · exact s.separate (by decide : (1:I).val+3 ≤ (7:I).val) bad.symm

#print axioms forced
#print axioms impossible
end PeelWindow
