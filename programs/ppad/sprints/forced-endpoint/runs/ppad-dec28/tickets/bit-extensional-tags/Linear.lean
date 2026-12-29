import Mathlib.Data.Bool.Basic
import Mathlib.Tactic.ByContra

/-! Compress the mask experiments. A signal means the observed bit
differs from its answer on the empty mask. A doubled experiment with
both companions is allowed to have an arbitrary signal. -/
namespace ShortScan
abbrev Word (n : ℕ) := Fin n → Bool
abbrev Mask (n : ℕ) := Word n → Prop

variable {n : ℕ} {y z : Word n}
def side (i : Fin n) (c : Bool) : Mask n := fun x => x i = c
def zeroMask : Mask n := fun _ => False

def changes (s : Mask n → Prop) (i : Fin n) :=
  s (side i false) ∧ s (side i true)
def quiet (s : Mask n → Prop) (i : Fin n) :=
  ¬s (side i false) ∧ ¬s (side i true)
def common (s : Mask n → Prop) : Mask n :=
  fun x => ∀ i c, s (side i c) → x i = c

open Classical in
noncomputable def read (s : Mask n → Prop) (p bg : Mask n) : Word n :=
  fun j => decide (s fun x => bg x ∨ (p x ∧ x j = true))

variable {s : Mask n → Prop}

theorem coordinate (ne : y ≠ z) : ∃ i, y i ≠ z i := by
  by_contra! h
  exact ne (funext h)

theorem separated (empty : ∀ p, ¬p y → ¬p z → ¬s p)
    (i : Fin n) (both : changes s i) : y i ≠ z i := by
  have a := empty (side i false)
  have b := empty (side i true)
  unfold changes at both
  unfold side at *
  cases hy : y i <;> cases hz : z i <;> simp_all

-- A singleton signal on y. Test y's side in a two-sided split, or
-- test the intersection of all positive sides when no such split exists.
theorem decodeSingle (empty : ∀ p, ¬p y → ¬p z → ¬s p)
    (signal : ∀ p, p y → ¬p z → s p)
    (p : Mask n) (hy : p y) (hz : ¬p z) : read s p zeroMask = y := by
  classical
  funext j
  unfold read
  let q : Mask n := fun x => zeroMask x ∨ (p x ∧ x j = true)
  have nz : ¬q z := by simp [q,zeroMask,hz]
  cases h : y j
  · have e := empty q (by simp [q,zeroMask,h]) nz
    exact decide_eq_false e
  · have e := signal q (by simp [q,zeroMask,hy,h]) nz
    exact decide_eq_true e

theorem bothSides (empty : ∀ p, ¬p y → ¬p z → ¬s p)
    (signal : ∀ p, p y → ¬p z → s p)
    (i : Fin n) (both : changes s i) :
    ∃ c, read s (side i c) zeroMask = y :=
  ⟨y i, decodeSingle empty signal _ rfl (Ne.symm (separated empty i both))⟩

theorem intersect (ne : y ≠ z) (empty : ∀ p, ¬p y → ¬p z → ¬s p)
    (signal : ∀ p, p y → ¬p z → s p) (no : ∀ i, ¬changes s i) :
    (∃ i c, s (side i c)) ∧ read s (common s) zeroMask = y := by
  obtain ⟨i, h⟩ := coordinate ne
  have pos := signal (side i (y i)) rfl (Ne.symm h)
  refine ⟨⟨i, y i, pos⟩, decodeSingle empty signal _ ?_ ?_⟩
  · intro j c hit
    by_contra hj
    have zc : z j = c := by
      by_contra bad
      exact empty (side j c) hj bad hit
    have other := signal (side j (y j)) rfl (by unfold side; rw [zc]; exact Ne.symm hj)
    apply no j
    unfold changes
    cases hy : y j <;> cases c <;> simp_all
  · intro inc
    exact h (inc i (y i) pos).symm

-- A pure interaction. Neither single change is visible, whereas both
-- together are. Any pair of quiet opposite sides separates the words.
theorem interaction (ne : y ≠ z) (signal : ∀ p, s p ↔ p y ∧ p z) :
    (∃ i, quiet s i) ∧ ∀ i, quiet s i →
    read s (side i true) (side i false) = y ∨
    read s (side i true) (side i false) = z := by
  have iff (i : Fin n) : quiet s i ↔ y i ≠ z i := by
    unfold quiet
    rw [signal, signal]
    unfold side
    cases y i <;> cases z i <;> decide
  obtain ⟨k,hk⟩ := coordinate ne
  refine ⟨⟨k,(iff k).mpr hk⟩, ?_⟩
  intro i hi
  have diff := (iff i).mp hi
  cases hy : y i
  · right
    have hz : z i = true := by cases e : z i <;> simp_all
    funext j
    simp [read,signal,side,hy,hz]
  · left
    have hz : z i = false := by cases e : z i <;> simp_all
    funext j
    simp [read,signal,side,hy,hz]

#print axioms separated
#print axioms bothSides
#print axioms intersect
#print axioms interaction
end ShortScan
