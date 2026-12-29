import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Abel

/- Face direction separation for a prime number of blocks. The last
   theorem applies to any fixed list of nonzero comparison matrices. -/
namespace ShiftFaces

variable {p k : ℕ} [Fact p.Prime] {V : Type} [Zero V]

abbrev Label (p k : ℕ) := Option (Fin k) × ZMod p
abbrev Shift (p k : ℕ) := Fin k → ZMod p

def block (a : Shift p k) : Label p k → ZMod p
  | (none, x) => x
  | (some i, x) => x + a i

/-- A zero-diagonal matrix constant on each row block.
    This weaker condition already suffices for symmetric cut directions. -/
def Respects (a : Shift p k) (M : Label p k → Label p k → V) : Prop :=
  (∀ x, M x x = 0) ∧ ∀ x x' y, block a x = block a x' → M x y = M x' y

omit [Zero V] in
theorem periodic (f : ZMod p → V) (d : ZMod p) (hd : d ≠ 0)
    (step : ∀ x, f (x+d) = f x) (x y : ZMod p) : f y = f x := by
  have iter (n : ℕ) : f (x + n*d) = f x := by
    induction n with
    | zero => simp
    | succ n ih => rw [Nat.cast_succ, add_mul, one_mul, ← add_assoc, step, ih]
  have h := iter ((y-x)/d).val
  rwa [ZMod.natCast_zmod_val, div_mul_cancel₀ _ hd, add_sub_cancel] at h

theorem separated {a b : Shift p k} {M : Label p k → Label p k → V}
    (ha : Respects a M) (hb : Respects b M) (ne : a ≠ b) :
    ∀ x y, M x y = 0 := by
  obtain ⟨i,hi⟩ := Function.ne_iff.mp ne
  intro x y
  let f := fun z => M (none,z) y
  have step (z : ZMod p) : f (z + (a i - b i)) = f z := by
    calc
      _ = M (some i,z-b i) y := ha.2 _ _ _ (by simp only [block]; abel)
      _ = f z := hb.2 _ _ _ (by simp [block])
  calc
    M x y = f (block a x) := ha.2 _ _ _ rfl
    _ = f (block a y) := periodic f _ (sub_ne_zero.mpr hi) step _ _
    _ = M y y := ha.2 _ _ _ rfl
    _ = 0 := ha.1 y

theorem avoid {b : ℕ} (M : Fin b → Label p k → Label p k → V)
    (nz : ∀ i, ∃ x y, M i x y ≠ 0) (few : b < p^k) :
    ∃ a : Shift p k, ∀ i, ¬ Respects a (M i) := by
  classical
  by_contra! bad
  choose loser lost using bad
  have inj : Function.Injective loser := by
    intro a c e
    by_contra ne
    have h := lost c
    rw [← e] at h
    obtain ⟨x,y,hxy⟩ := nz (loser a)
    exact hxy (separated (lost a) h ne x y)
  have cnt := Fintype.card_le_of_injective loser inj
  simp [Shift, Fintype.card_fun, ZMod.card] at cnt
  exact (Nat.not_le.mpr few) cnt

#print axioms separated
#print axioms avoid
end ShiftFaces
