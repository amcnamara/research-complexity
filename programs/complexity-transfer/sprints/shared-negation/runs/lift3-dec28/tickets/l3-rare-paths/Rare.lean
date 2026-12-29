import Mathlib.Algebra.Group.Hom.Defs
import Mathlib.Algebra.Group.Basic
import Mathlib.Tactic.Linarith

namespace RarePaths

-- The domain is the active coefficient space. The bit's specification
-- need only be true if the combined system has trivial kernel.
variable {X Y U V : Type*} [AddCommGroup X] [AddCommGroup Y]
  [AddCommGroup U] [AddCommGroup V]

def Independent (A : X →+ Y) (B : X →+ U) (C : X →+ V) : Prop :=
  ∀ x, A x = 0 → B x = 0 → C x = 0 → x = 0

def Correct (A : X →+ Y) (B : X →+ U) (C : X →+ V)
    (t : Y) (test : V → Prop) : Prop :=
  Independent A B C → ∀ y, test y ↔ ∃ x, A x = t ∧ B x = 0 ∧ C x = y

theorem target_sound (A : X →+ Y) (B : X →+ U) (C : X →+ V)
    (t : Y) (test : V → Prop) (h : Correct A B C t test)
    (inj : Independent A B C) :
    (∃ y, test y) → ∃ x, A x = t := by
  rintro ⟨y, hy⟩
  obtain ⟨x, hx, _⟩ := (h inj y).mp hy
  exact ⟨x, hx⟩

theorem target_complete (A : X →+ Y) (B : X →+ U) (C : X →+ V)
    (t : Y) (test : V → Prop) (h : Correct A B C t test)
    (inj : Independent A B C)
    (onto : ∀ b : U, ∃ x, A x = 0 ∧ B x = b) :
    (∃ x, A x = t) → ∃ y, test y := by
  rintro ⟨x, hx⟩
  obtain ⟨z, hz, hb⟩ := onto (- B x)
  refine ⟨C (x+z), (h inj _).mpr ⟨x+z, ?_, ?_, rfl⟩⟩
  · rw [map_add, hx, hz, add_zero]
  · rw [map_add, hb, add_neg_cancel]

-- B is any longer prefix with the indicated common shorter prefix.
theorem suffix_reject {W : Type*} [AddCommGroup W]
    (A : X →+ Y) (B : X →+ U) (C : X →+ V) (firstRows : X →+ W)
    (test : V → Prop) (h : Correct A B C 0 test)
    (nested : ∀ x, B x = 0 → firstRows x = 0)
    (small : ∀ x, A x = 0 → firstRows x = 0 → x = 0) :
    ¬ ∃ y, y ≠ 0 ∧ test y := by
  have inj : Independent A B C := fun x ha hb _ => small x ha (nested x hb)
  rintro ⟨y, ne, hy⟩
  obtain ⟨x, ha, hb, hx⟩ := (h inj y).mp hy
  apply ne
  rw [← hx, small _ ha (nested _ hb), map_zero]

theorem suffix_accept (A : X →+ Y) (B : X →+ U) (C : X →+ V)
    (test : V → Prop) (h : Correct A B C 0 test)
    (inj : Independent A B C) (large : ∃ x, x ≠ 0 ∧ A x = 0 ∧ B x = 0) :
    ∃ y, y ≠ 0 ∧ test y := by
  obtain ⟨x, ne, ha, hb⟩ := large
  exact ⟨C x, fun he => ne (inj _ ha hb he), (h inj _).mpr ⟨x, ha, hb, rfl⟩⟩

-- Majority guarantees after fixing the draws. Natural subtraction is
-- avoided on the guard boundaries to cover small ranks exactly.
theorem window (a g r n : ℕ) (pos : 0 < g) (low : a ≤ n) (top : n < a+g)
    (G C : ℕ → Prop) (yes : Prop)
    (guardYes : ∀ q, a ≤ r+q+g → G q)
    (guardNo : ∀ q, r+q+2*g ≤ a → ¬G q)
    (sound : ∀ q, n < r+q+3*g → C q → yes)
    (complete : ∀ q, r+q ≤ n → n < r+q+2*g → yes → C q)
    (rank : r ≤ n) :
    yes ↔ ∃ q, q ≤ a ∧ g ∣ q ∧ G q ∧ C q := by
  constructor
  · intro h
    let q := g * ((a-r) / g)
    have le : q ≤ a-r := Nat.mul_div_le _ _
    have close : a-r < q + g := by
      have hmod := Nat.mod_lt (a-r) pos
      have eq := Nat.mod_add_div (a-r) g
      change (a-r) % g + q = a-r at eq
      omega
    exact ⟨q, by omega, dvd_mul_right _ _, guardYes q (by omega),
      complete q (by omega) (by omega) h⟩
  · rintro ⟨q, _, _, hg, hc⟩
    have : ¬ r+q+2*g ≤ a := fun h => guardNo q h hg
    exact sound q (by omega) hc

-- Use an arbitrary separator on each labelled coordinate. Neither
-- individual separator is assumed to compute its predicate on the gap.
theorem annihilator_union {ι S : Type*} (D C : ι → S → Prop) (full : S → Prop)
    (cover : ∀ s, ¬full s ↔ ∃ i, D i s)
    (accept : ∀ i s, D i s → C i s) (reject : ∀ i s, full s → ¬ C i s)
    (s : S) : (∃ i, C i s) ↔ ¬full s := by
  constructor
  · rintro ⟨i, h⟩ f
    exact reject i s f h
  · intro h
    obtain ⟨i, hd⟩ := (cover s).mp h
    exact ⟨i, accept i s hd⟩

#print axioms target_sound
#print axioms target_complete
#print axioms suffix_reject
#print axioms suffix_accept
#print axioms window
#print axioms annihilator_union

end RarePaths
