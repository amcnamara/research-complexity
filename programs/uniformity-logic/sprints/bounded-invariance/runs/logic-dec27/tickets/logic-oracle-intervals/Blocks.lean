import Std.Tactic

/-! A single bounded unary threshold test recovers a block of a minimum.
    k gives a unary length, not its bit size. S counts fixed bits for
    one choice of description, padding factor B and word length. -/

namespace MinimumBlocks

def sizes (k : Nat → Nat → Nat) (S B m base : Nat) : Prop :=
  ∀ j, j < m → ∀ z, z < base →
    2^(S+B*j) ≤ k j z ∧ k j z < 2^(S+B*j+1)

theorem clock (k : Nat → Nat → Nat) (S B m base C : Nat)
    (code : sizes k S B m base) (pos : 1 ≤ B) (pad : C ≤ 2^(B-1))
    (i j u z : Nat) (lt : i < j) (legal : j < m) (hu : u < base) (hz : z < base) :
    2^(C*(k i u + 1)) ≤ 2^(k j z) := by
  have earlier : k i u + 1 ≤ 2^(S+B*i+1) :=
    (code i (by omega) u hu).2
  have jump : B*i+B ≤ B*j := by
    rw [← Nat.mul_succ]
    exact Nat.mul_le_mul_left B lt
  have gap : B-1+(S+B*i+1) ≤ S+B*j := by omega
  have mul := Nat.mul_le_mul pad earlier
  apply Nat.pow_le_pow_right (by decide)
  rw [← Nat.pow_add] at mul
  exact Nat.le_trans mul (Nat.le_trans (Nat.pow_le_pow_right (by decide) gap)
    (code j legal z hz).1)

abbrev Word := Nat → Nat
abbrev Slice := Word → Prop
abbrev Replies := Nat → Nat → Prop

def first (base : Nat) (row : Nat → Prop) (x : Nat) : Prop :=
  x < base ∧ row x ∧ ∀ u, u < x → ¬ row u

def smallest (L : Slice) (w : Word) (m : Nat) : Prop :=
  L w ∧ ∀ j, j < m → ∀ x, L x → (∀ i, i < j → x i = w i) → w j ≤ x j

/-- The semantics on the chosen description once the earlier calls
    all finish. A guessed word may witness this threshold precisely
    when each of its earlier blocks is the first yes in its row. -/
def test (L : Slice) (D : Replies) (base m : Nat) : Prop :=
  ∀ j, j < m → ∀ z, z < base →
    (D j z ↔ ∃ x, L x ∧ x j ≤ z ∧ ∀ i, i < j → first base (D i) (x i))

theorem absent (L : Slice) (D : Replies) (base m : Nat) (rule : test L D base m)
    (empty : ∀ x, ¬ L x) :
    ∀ j, j < m → ∀ z, z < base → ¬ D j z := by
  intro j hj z hz ok
  obtain ⟨x, hx, _⟩ := (rule j hj z hz).mp ok
  exact empty x hx

theorem recover (L : Slice) (D : Replies) (base m : Nat) (rule : test L D base m)
    (w : Word) (minWord : smallest L w m) (fits : ∀ i, i < m → w i < base)
    (j : Nat) (hj : j < m) :
    first base (D j) (w j) ∧ ∀ z, z < base → (D j z ↔ w j ≤ z) := by
  induction j using Nat.strongRecOn with
  | ind j ih =>
    have answers : ∀ z, z < base → (D j z ↔ w j ≤ z) := by
      intro z hz
      rw [rule j hj z hz]
      constructor
      · rintro ⟨x, hx, xz, prev⟩
        apply Nat.le_trans _ xz
        apply minWord.2 j hj x hx
        intro i hi
        obtain ⟨hxB, yes, no⟩ := prev i hi
        obtain ⟨found, range⟩ := ih i hi (by omega)
        have right := (range _ hxB).mp yes
        have left : ¬ w i < x i := fun h => no _ h found.2.1
        omega
      · intro wz
        exact ⟨w, minWord.1, wz, fun i hi => (ih i hi (by omega)).1⟩
    have valid := fits j hj
    refine ⟨⟨valid, (answers _ valid).mpr (Nat.le_refl _), ?_⟩, answers⟩
    intro u small yes
    have := (answers u (by omega)).mp yes
    omega

#print axioms clock
#print axioms absent
#print axioms recover

end MinimumBlocks
