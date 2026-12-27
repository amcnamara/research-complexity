import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Prod
import Mathlib.Logic.Function.Iterate

/- Missing steps stay put. Physical self-links are forbidden.
   A line of length w + 1 has w actual steps. -/
namespace ConnectedClock
open Function
variable {C : Type}

structure Axis (C : Type) where
  f : C → C
  b : C → C
  undo : ∀ x, f x ≠ x → b (f x) = x
  redo : ∀ x, b x ≠ x → f (b x) = x

namespace Axis
variable (a : Axis C) (z : C)

def Moves (m : ℕ) : Prop := ∀ i < m, a.f (a.f^[i] z) ≠ a.f^[i] z

theorem cancel (start : a.b z = z) {i j : ℕ}
    (x : a.Moves z i) (y : a.Moves z j)
    (eq : a.f^[i] z = a.f^[j] z) : i = j := by
  induction i generalizing j with
  | zero =>
    cases j with
    | zero => rfl
    | succ j =>
      have u := a.undo _ (y j (by omega))
      rw [iterate_zero_apply, iterate_succ_apply'] at eq
      rw [← eq, start] at u
      exact False.elim (y j (by omega) (eq.symm.trans u))
  | succ i ih =>
    cases j with
    | zero =>
      have u := a.undo _ (x i (by omega))
      rw [iterate_zero_apply, iterate_succ_apply'] at eq
      rw [eq, start] at u
      exact False.elim (x i (by omega) (eq.trans u))
    | succ j =>
      rw [iterate_succ_apply', iterate_succ_apply'] at eq
      have e := congrArg a.b eq
      rw [a.undo _ (x i (by omega)), a.undo _ (y j (by omega))] at e
      exact congrArg Nat.succ (ih (fun k h => x k (by omega))
        (fun k h => y k (by omega)) e)

structure Line (w : ℕ) : Prop where
  start : a.b z = z
  clear : a.Moves z w
  last : a.f (a.f^[w] z) = a.f^[w] z

theorem finish [Finite C] (start : a.b z = z) : ∃ w, a.Line z w := by
  classical
  have stop : ∃ w, a.f (a.f^[w] z) = a.f^[w] z := by
    by_contra no
    have runs (n) : a.Moves z n := fun j _ e => no ⟨j,e⟩
    exact not_injective_infinite_finite (fun k => a.f^[k] z)
      (fun i j => a.cancel z start (runs i) (runs j))
  exact ⟨Nat.find stop, start, fun _ h => Nat.find_min stop h, Nat.find_spec stop⟩

variable {a z} {w : ℕ}

theorem Line.unique (r : a.Line z w) {i j : ℕ} (hi : i ≤ w) (hj : j ≤ w)
    (eq : a.f^[i] z = a.f^[j] z) : i = j :=
  a.cancel z r.start (fun k h => r.clear k (by omega)) (fun k h => r.clear k (by omega)) eq

theorem Line.reset (r : a.Line z w) (i : ℕ) (hi : i ≤ w) :
    a.b^[w] (a.f^[i] z) = z := by
  suffices ∀ p ≥ i, a.b^[p] (a.f^[i] z) = z from this w hi
  induction i with
  | zero => exact fun p _ => iterate_fixed r.start p
  | succ i ih =>
    intro p hp
    cases p with
    | zero => omega
    | succ p =>
      rw [iterate_succ_apply a.b, iterate_succ_apply' a.f,
        a.undo _ (r.clear i (by omega))]
      exact ih (by omega) p (by omega)

theorem Line.forward (r : a.Line z w) (i : ℕ) (hi : i ≤ w) :
    ∃ j ≤ w, a.f (a.f^[i] z) = a.f^[j] z := by
  rcases hi.eq_or_lt with e|l
  · subst i; exact ⟨w, le_rfl, r.last⟩
  · exact ⟨i+1, l, (iterate_succ_apply' _ _ _).symm⟩

theorem Line.backward (r : a.Line z w) (i : ℕ) (hi : i ≤ w) :
    ∃ j ≤ w, a.b (a.f^[i] z) = a.f^[j] z := by
  cases i with
  | zero => exact ⟨0, Nat.zero_le _, r.start⟩
  | succ i =>
    refine ⟨i, by omega, ?_⟩
    rw [iterate_succ_apply', a.undo _ (r.clear i (by omega))]
end Axis

structure Board (C : Type) where
  h : Axis C
  v : Axis C
  ff : Function.Commute h.f v.f
  fb : Function.Commute h.f v.b
  bf : Function.Commute h.b v.f
  bb : Function.Commute h.b v.b
  connected : ∀ P : C → Prop, (∃ x, P x) →
    (∀ x, P x → P (h.f x) ∧ P (h.b x) ∧ P (v.f x) ∧ P (v.b x)) → ∀ x, P x

namespace Board
variable (s : Board C)

theorem corner (x : C) (m n : ℕ)
    (a : s.h.b (s.h.b^[m] x) = s.h.b^[m] x)
    (b : s.v.b (s.v.b^[n] x) = s.v.b^[n] x) :
    ∃ z, s.h.b z = z ∧ s.v.b z = z := by
  refine ⟨s.h.b^[m] (s.v.b^[n] x), ?_, ?_⟩
  · rw [s.bb.iterate_iterate m n x, s.bb.iterate_right n _, a]
  · rw [s.bb.symm.iterate_right m _, b]

def pos (z : C) {w u : ℕ} (p : Fin (w+1) × Fin (u+1)) :=
  s.h.f^[p.1.val] (s.v.f^[p.2.val] z)

variable {z : C} {w u : ℕ}

theorem distinct (r : s.h.Line z w) (t : s.v.Line z u) :
    Injective (s.pos z (w := w) (u := u)) := by
  rintro ⟨i,j⟩ ⟨a,b⟩ e
  change s.h.f^[i.val] (s.v.f^[j.val] z) = s.h.f^[a.val] (s.v.f^[b.val] z) at e
  have h := congrArg (s.v.b^[u]) e
  rw [s.fb.symm.iterate_iterate u i.val _, s.fb.symm.iterate_iterate u a.val _,
    t.reset j.val (by omega), t.reset b.val (by omega)] at h
  rw [s.ff.iterate_iterate i.val j.val _, s.ff.iterate_iterate a.val b.val _] at e
  have v := congrArg (s.h.b^[w]) e
  rw [s.bf.iterate_iterate w j.val _, s.bf.iterate_iterate w b.val _,
    r.reset i.val (by omega), r.reset a.val (by omega)] at v
  exact Prod.ext (Fin.ext (r.unique (by omega) (by omega) h))
    (Fin.ext (t.unique (by omega) (by omega) v))

theorem covers (r : s.h.Line z w) (t : s.v.Line z u) :
    Surjective (s.pos z (w := w) (u := u)) := by
  let P (x : C) := ∃ i ≤ w, ∃ j ≤ u, s.h.f^[i] (s.v.f^[j] z) = x
  have all : ∀ x, P x := by
    apply s.connected P ⟨z, 0, by omega, 0, by omega, rfl⟩
    rintro _ ⟨i, hi, j, hj, rfl⟩
    obtain ⟨a, ha, ea⟩ := r.forward i hi
    obtain ⟨b, hb, eb⟩ := r.backward i hi
    obtain ⟨d, hd, ed⟩ := t.forward j hj
    obtain ⟨e, he, ee⟩ := t.backward j hj
    refine ⟨⟨a, ha, j, hj, ?_⟩, ⟨b, hb, j, hj, ?_⟩, ⟨i, hi, d, hd, ?_⟩, ⟨i, hi, e, he, ?_⟩⟩
    · rw [s.ff.iterate_iterate i j _, s.ff.iterate_right j _, ea, s.ff.iterate_iterate a j _]
    · rw [s.ff.iterate_iterate i j _, s.bf.iterate_right j _, eb, s.ff.iterate_iterate b j _]
    · rw [s.ff.symm.iterate_right i _, ed]
    · rw [s.fb.symm.iterate_right i _, ee]
  intro x
  obtain ⟨i, hi, j, hj, e⟩ := all x
  exact ⟨(⟨i, by omega⟩, ⟨j, by omega⟩), e⟩

theorem square [Fintype C] (r : s.h.Line z w) (t : s.v.Line z u) (Z : C → Prop)
    (row : ∀ j : Fin (u+1), ∃! i : Fin (w+1), Z (s.pos z (i, j)))
    (col : ∀ i : Fin (w+1), ∃! j : Fin (u+1), Z (s.pos z (i, j))) :
    w = u ∧ Fintype.card C = (w+1)^2 := by
  let p := fun i => Classical.choose (col i)
  have zero : ∀ i, Z (s.pos z (i, p i)) := fun i => (Classical.choose_spec (col i)).1
  have e : Bijective p := by
    constructor
    · intro i i' h
      have atP := zero i
      rw [h] at atP
      exact (row _).unique atP (zero i')
    · intro j
      obtain ⟨i, h, _⟩ := row j
      exact ⟨i, (col i).unique (zero i) h⟩
  have same := Fintype.card_congr (Equiv.ofBijective p e)
  rw [Fintype.card_fin, Fintype.card_fin] at same
  have total := Fintype.card_congr
    (Equiv.ofBijective (s.pos z) ⟨s.distinct r t, s.covers r t⟩)
  rw [Fintype.card_prod, Fintype.card_fin, Fintype.card_fin, ← same] at total
  exact ⟨by omega, total.symm.trans (pow_two _).symm⟩

end Board

#print axioms Axis.finish
#print axioms Board.corner
#print axioms Board.distinct
#print axioms Board.covers
#print axioms Board.square
end ConnectedClock
