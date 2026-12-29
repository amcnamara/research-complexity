import Mathlib.Data.Fin.Basic
import Mathlib.Tactic

/-!
Local obligations of the right-to-left update and reciprocal paths.
All states here are for saturated children. The hypotheses on the parent
positions and the outcomes of the canonical visible fills are separate.
-/
namespace Hybrid

abbrev Row := Fin 3

def common (x y : Row) : Row :=
  if x ≠ 0 ∧ y ≠ 0 then 0 else if x ≠ 1 ∧ y ≠ 1 then 1 else 2

theorem meet : ∀ x y, common x y ≠ x ∧ common x y ≠ y := by decide

/-- b is the normal state, d the reported label. The trial can only
change a child of the perturbed slot. -/
def pad (b d trial : Row) := if d = b then common b trial else common b d

theorem pad_normal (b d trial : Row) : pad b d trial ≠ b := by
  unfold pad
  split <;> apply (meet _ _).1

/-- An untested slot with an old label before the update frontier
may respond to the new digit. -/
theorem on_new (b old new trial : Row)
    (h : new = old ∨ (old = b ∧ new = trial)) :
    pad b old trial ≠ new := by
  unfold pad
  rcases h with rfl | ⟨rfl, rfl⟩
  · split
    · next he => exact he.symm ▸ (meet b trial).1
    · exact (meet _ _).2
  · simp only [if_true]
    exact (meet _ _).2

/-- On the old side the later label may be new. If a tested suffix
slot is the parent, both the new and old labels are the baseline. -/
theorem on_old (b old label trial actual : Row)
    (h : old = label ∨ old = b)
    (k : actual = old ∨ (label = b ∧ actual = trial)) :
    pad b label trial ≠ actual := by
  rcases k with rfl | ⟨rfl, rfl⟩
  · rcases h with rfl | rfl
    · exact on_new _ _ _ _ (.inl rfl)
    · exact pad_normal _ _ _
  · unfold pad
    rw [if_pos rfl]
    exact (meet _ _).2

/-- With earlier prefix fixed and all untested positions normal, the
two positive tests identify a label, in either direction. -/
theorem two_positives (actual guess : Row) :
    (∀ a : Row, a ≠ guess → a ≠ actual) ↔ actual = guess := by
  constructor
  · intro h
    exact by_contra fun e => h actual e rfl
  · rintro rfl a ha
    exact ha

/-- If the switched digit is exceptional and legal, both the actual
and the claimed rows at the switch must be nonnormal. -/
theorem exceptional : ∀ b actual guess : Row, actual ≠ b → guess ≠ b →
    (common b guess ≠ actual ↔ actual = guess) := by decide

/-- When reconstructing that field it suffices to find the forbidden
positive among normal trials. -/
theorem recover (b actual : Row) (off : actual ≠ b) :
    ∃! a : Row, a ≠ b ∧ ¬ a ≠ actual := by
  exact ⟨actual, ⟨off, not_not.mpr rfl⟩, fun _ h => not_not.mp h.2⟩

/-- The order condition used for the unknown-label update. -/
theorem child_after_test {i t j k : ℕ} (it : i ≤ t) (test : t ≤ j) (child : j < k) :
    i < k ∧ t < k := by omega

section Path

variable {Y : Type} (P : Y → Y) (S : Y → Bool)
  (inv : ∀ y, P (P y) = y) (flip : ∀ y, S (P y) = !S y)

/-- With one valid transcript for every prefix of each schedule, its
vertices can be identified by their start, index and entrance/exit bit.
The extra point at 0 is the core vertex. -/
def path (last : ℕ) (z : Y × ℕ) : Y × ℕ :=
  if z.2 = 2*last then (P z.1, z.2)
  else if z.2 % 2 = 0 then (z.1, z.2 + 1)
  else (z.1, z.2 - 1)

def color (z : Y × ℕ) : Bool := if z.2 % 2 = 0 then S z.1 else !S z.1

include inv flip in
theorem reciprocal (last : ℕ) (z : Y × ℕ) (ok : z.2 ≤ 2*last) :
    (path P last z).2 ≤ 2*last ∧ path P last (path P last z) = z ∧
      color S (path P last z) = !color S z := by
  rcases z with ⟨y, i⟩
  change i ≤ _ at ok
  by_cases top : i = 2*last
  · subst i
    simp [path, color, inv, flip]
  by_cases even : i % 2 = 0
  · have off : i + 1 ≠ 2*last := by omega
    have odd : (i + 1) % 2 ≠ 0 := by omega
    simp [path, color, top, even, off, odd]
    omega
  · have off : i - 1 ≠ 2*last := by omega
    have back : i - 1 + 1 = i := by omega
    have prev : (i - 1) % 2 = 0 := by omega
    simp [path, color, top, even, off, prev, back]
    omega

end Path

#print axioms on_new
#print axioms on_old
#print axioms two_positives
#print axioms exceptional
#print axioms recover
#print axioms child_after_test
#print axioms reciprocal
end Hybrid
