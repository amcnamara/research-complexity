import Mathlib.Dynamics.PeriodicPts.Lemmas
import Mathlib.Data.Fintype.Prod

/-! After the balance and closed-cycle arguments, each cycle has a mark
and there is a unique joint mark. Recover the entire set of cells. -/
namespace SquareClock
open Function

variable {C : Type}

structure Frame (C : Type) where
  h : C → C
  v : C → C
  X : C → Prop
  Y : C → Prop
  z : C
  hi : Injective h
  vi : Injective v
  commute : Function.Commute h v
  fixedX : ∀ x, X (v x) ↔ X x
  fixedY : ∀ x, Y (h x) ↔ Y x
  startX : X z
  startY : Y z
  joint : ∀ x, X x → Y x → x = z
  toX : ∀ x, ∃ a n, X a ∧ h^[n] a = x
  toY : ∀ x, ∃ a n, Y a ∧ v^[n] a = x

private theorem along {f : C → C} {P : C → Prop} (fix : ∀ x, P (f x) ↔ P x)
    (x : C) (n : ℕ) : P (f^[n] x) ↔ P x := by
  induction n with
  | zero => rfl
  | succ n ih => rw [iterate_succ_apply', fix, ih]

namespace Frame
variable (w : Frame C)

noncomputable abbrev width := minimalPeriod w.h w.z
noncomputable abbrev height := minimalPeriod w.v w.z
def pos (p : Fin w.width × Fin w.height) := w.h^[p.1.val] (w.v^[p.2.val] w.z)

theorem positionsDistinct : Injective w.pos := by
  rintro ⟨a, b⟩ ⟨c, d⟩ e
  change w.h^[a.val] (w.v^[b.val] w.z) = w.h^[c.val] (w.v^[d.val] w.z) at e
  let k := w.width - c.val
  have loop : w.h^[k] (w.h^[c.val] w.z) = w.z := by
    rw [← iterate_add_apply, Nat.sub_add_cancel c.isLt.le]
    exact iterate_minimalPeriod
  rw [w.commute.iterate_iterate _ _ _, w.commute.iterate_iterate _ _ _] at e
  have f := congrArg (w.h^[k]) e
  change w.h^[k] (w.v^[b.val] (w.h^[a.val] w.z)) =
    w.h^[k] (w.v^[d.val] (w.h^[c.val] w.z)) at f
  rw [w.commute.iterate_iterate _ _ _, w.commute.iterate_iterate _ _ _, loop] at f
  have x := (along w.fixedX w.z d.val).2 w.startX
  rw [← f, along w.fixedX] at x
  have y : w.Y (w.h^[k] (w.h^[a.val] w.z)) := by
    rw [along w.fixedY, along w.fixedY]
    exact w.startY
  have ret := w.joint _ x y
  have eq := w.hi.iterate k (ret.trans loop.symm)
  rw [ret] at f
  exact Prod.ext (Fin.ext ((iterate_eq_iterate_iff_of_lt_minimalPeriod a.isLt c.isLt).mp eq))
    (Fin.ext ((iterate_eq_iterate_iff_of_lt_minimalPeriod b.isLt d.isLt).mp f))

variable [Fintype C]

theorem positionsCover : Surjective w.pos := by
  intro x
  obtain ⟨y, a, xy, rfl⟩ := w.toX x
  obtain ⟨z, b, yz, rfl⟩ := w.toY y
  have eq := w.joint _ ((along w.fixedX z b).mp xy) yz
  subst z
  have p := minimalPeriod_pos_of_mem_periodicPts (w.hi.mem_periodicPts w.z)
  have q := minimalPeriod_pos_of_mem_periodicPts (w.vi.mem_periodicPts w.z)
  refine ⟨(⟨a % w.width, Nat.mod_lt _ p⟩, ⟨b % w.height, Nat.mod_lt _ q⟩), ?_⟩
  change w.h^[a % minimalPeriod w.h w.z] (w.v^[b % minimalPeriod w.v w.z] w.z) =
    w.h^[a] (w.v^[b] w.z)
  rw [iterate_mod_minimalPeriod_eq, w.commute.iterate_iterate _ _ _,
    iterate_mod_minimalPeriod_eq, w.commute.iterate_iterate _ _ _]

theorem square (Z : C → Prop)
    (row : ∀ b, ∃! a, Z (w.pos (a,b))) (col : ∀ a, ∃! b, Z (w.pos (a,b))) :
    w.width = w.height ∧ Fintype.card C = w.width * w.width := by
  let f := fun a => Classical.choose (col a)
  have hit : ∀ a, Z (w.pos (a,f a)) := fun a => (Classical.choose_spec (col a)).1
  have bi : Bijective f := by
    constructor
    · intro a b h
      have eq := hit a
      rw [h] at eq
      exact (row _).unique eq (hit b)
    · intro b
      obtain ⟨a, h, _⟩ := row b
      exact ⟨a, (col a).unique (hit a) h⟩
  have eq := Fintype.card_congr (Equiv.ofBijective f bi)
  rw [Fintype.card_fin, Fintype.card_fin] at eq
  have total := Fintype.card_congr
    (Equiv.ofBijective w.pos ⟨w.positionsDistinct, w.positionsCover⟩)
  rw [Fintype.card_prod, Fintype.card_fin, Fintype.card_fin, ← eq] at total
  exact ⟨eq, total.symm⟩

#print axioms positionsDistinct
#print axioms positionsCover
#print axioms square
end Frame
end SquareClock
