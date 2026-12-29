import Std

/- Generated states only. During filling at most one coordinate can be
   pending. During marking every coordinate is complete. -/
namespace LocalProbes
variable {V F : Type}

def InPhase (s : V → Nat) : Prop :=
  (∀ j, s j = 17 ∨ s j = 18) ∨
  (∃ p, ∀ j, j ≠ p → s j = 0 ∨ s j = 17)

abbrev Flag (n : Nat) : Prop := 2 ≤ n % 4

def Ready (s : V → Nat) (i : V) : Prop :=
  s i = 17 ∧ ∀ j, j ≠ i → s j = 18

def Seen (s : V → Nat) (i : V) : Prop :=
  ¬Flag (s i) ∧ ∀ j, j ≠ i → Flag (s j)

theorem mark (s : V → Nat) (i : V) (ok : InPhase s)
    (room : ∃ j k, j ≠ i ∧ k ≠ i ∧ j ≠ k) :
    Seen s i ↔ Ready s i := by
  constructor
  · intro h
    rcases ok with full | ⟨p, fill⟩
    · constructor
      · rcases full i with atI | atI
        · exact atI
        · exact False.elim (h.1 (by rw [atI]; decide))
      · intro j ne
        rcases full j with atJ | atJ
        · have := h.2 j ne
          rw [atJ] at this
          exact False.elim ((by decide : ¬Flag 17) this)
        · exact atJ
    · obtain ⟨j,k,ji,ki,jk⟩ := room
      have forced : ∀ a, a ≠ i → a = p := by
        intro a ai
        by_cases ap : a = p
        · exact ap
        have hi := h.2 a ai
        rcases fill a ap with z | z <;> rw [z] at hi <;> omega
      exact False.elim (jk ((forced j ji).trans (forced k ki).symm))
  · intro h
    constructor
    · rw [h.1]; decide
    · intro j ne
      rw [h.2 j ne]; decide

/-- The local row reads exactly one cell for each name. The relation is the
    graph of the stored array on a fully written, generated record. -/
theorem lastWrite (s : V → Nat) (i : V) (ok : InPhase s)
    (room : ∃ j k, j ≠ i ∧ k ≠ i ∧ j ≠ k)
    (a target : F → V) (R : F → V → Prop)
    (one : Ready s i → ∀ f j, R f j ↔ a f = j) :
    (Seen s i ∧ ∀ f, R f (target f)) ↔ (Ready s i ∧ a = target) := by
  rw [mark s i ok room]
  constructor
  · rintro ⟨ready, hit⟩
    exact ⟨ready, funext fun f => (one ready f _).mp (hit f)⟩
  · rintro ⟨ready, rfl⟩
    exact ⟨ready, fun f => (one ready f _).mpr rfl⟩

#print axioms mark
#print axioms lastWrite
end LocalProbes
