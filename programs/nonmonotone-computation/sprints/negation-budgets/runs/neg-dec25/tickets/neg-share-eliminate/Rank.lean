import Std

/-!
Extraction for OR of private blocks with one shared rank. Coordinates beyond
the first t are kept at zero. The conclusion uses one odd cut on one slice.
Constructing positive cuts and their sizes are separate arguments.
-/

namespace EliminationRank

variable {X : Type}
def put (v : Nat → X) (i : Nat) (x : X) : Nat → X :=
  fun j => if j = i then x else v j

def clean (h : X → Bool) (zero : X) (v : Nat → X) (i : Nat) : Prop :=
  (∀ j, h (v j) = false) ∧ (∀ j, i ≤ j → v j = zero)

def score (r : (Nat → X) → Nat) (out : (Nat → X) → Bool) (v : Nat → X) :=
  2 * r v + (out v).toNat

theorem block (h : X → Bool) (zero : X) (v : Nat → X) {i t : Nat}
    (start : clean h zero v i) (lt : i < t)
    (out : (Nat → X) → Bool) (correct : ∀ z, out z = true ↔ ∃ j, j < t ∧ h (z j) = true)
    (x : X) : out (put v i x) = h x := by
  apply Bool.eq_iff_iff.mpr
  rw [correct]
  constructor
  · rintro ⟨j, _, yes⟩
    by_cases eq : j = i
    · simpa [put, eq] using yes
    · simp [put, eq, start.1] at yes
  · intro yes
    exact ⟨i, lt, by simp [put, yes]⟩

theorem odd_cut (t : Nat) (h : X → Bool) (zero : X) (hz : h zero = false)
    (out : (Nat → X) → Bool) (r : (Nat → X) → Nat)
    (correct : ∀ v, out v = true ↔ ∃ j, j < t ∧ h (v j) = true)
    (base : ∀ v i, v i = zero → ∀ x, r v ≤ r (put v i x))
    (cap : ∀ v, r v < t) :
    ∃ i, i < t ∧ ∃ v, clean h zero v i ∧
      ∀ x, (h x = true ↔ 2 * r v + 1 ≤ score r out (put v i x)) := by
  apply Classical.byContradiction
  intro missing
  have reach : ∀ i, i ≤ t → ∃ v, clean h zero v i ∧ i ≤ r v := by
    intro i
    induction i with
    | zero =>
      intro _
      exact ⟨fun _ => zero, ⟨fun _ => hz, fun _ _ => rfl⟩, Nat.zero_le _⟩
    | succ i ih =>
      intro le
      obtain ⟨v, start, rank⟩ := ih (by omega)
      have inc := base v i (start.2 i (Nat.le_refl i))
      have jump : ∃ x, h x = false ∧ r v < r (put v i x) := by
        apply Classical.byContradiction
        intro none
        apply missing
        refine ⟨i, le, v, start, ?_⟩
        intro x
        unfold score
        rw [block h zero v start le out correct x]
        have lower := inc x
        cases b : h x with
        | true => simp; omega
        | false =>
          have stop : ¬r v < r (put v i x) := fun e => none ⟨x, b, e⟩
          simp
          omega
      obtain ⟨x, no, up⟩ := jump
      refine ⟨put v i x, ⟨?_, ?_⟩, by omega⟩
      · intro j
        by_cases e : j = i <;> simp [put, e, no, start.1]
      · intro j after
        simp [put, show j ≠ i by omega, start.2 j (by omega)]
  obtain ⟨v, _, lower⟩ := reach t (by omega)
  exact (Nat.not_le.mpr (cap v)) lower

theorem room (a b : Nat) (ha : 1 ≤ a) (hb : 2 ≤ b) :
    (3*(a-1)+1)*(b-1) < 3*(a*b-1) := by
  have pos : 1 ≤ a*b := Nat.mul_pos ha (by omega)
  have h : (3*(a-1)+1)*b + 2*b = 3*(a*b) := by
    rw [← Nat.add_mul, show 3*(a-1)+1+2 = 3*a by omega, Nat.mul_assoc]
  rw [Nat.mul_sub, Nat.mul_one]
  omega

#print axioms block
#print axioms odd_cut
#print axioms room
end EliminationRank
