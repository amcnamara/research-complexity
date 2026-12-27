import Assembly
import Mathlib.Data.Fintype.Card

/- An alternative to the carry fields. External input from the planar
   embedding is a face successor, face labels and Euler's equation. -/
namespace PlanarClock
open ConnectedClock CubicClock Function

abbrev Dir := Bool × Bool
def rev (i : Dir) : Dir := (i.1, !i.2)

variable {C : Type}

def axis (B : Board C) (i : Bool) : Axis C := if i then B.v else B.h
def step (B : Board C) (x : C) (i : Dir) : C :=
  if i.2 then (axis B i.1).f x else (axis B i.1).b x

def Full (B : Board C) := ∀ x i, step B x i ≠ x

def Separate (B : Board C) := ∀ x i j, step B x i ≠ x → step B x j ≠ x →
    step B x i = step B x j → i = j

def NoTriangle (B : Board C) := ∀ x i j k,
    step B x i ≠ x → step B (step B x i) j ≠ step B x i → step B x k ≠ x →
    step B (step B x i) j ≠ step B x k

theorem undo {B : Board C} (x : C) (i : Dir) (h : step B x i ≠ x) :
    step B (step B x i) (rev i) = x := by
  rcases i with ⟨i, _ | _⟩
  · exact (axis B i).redo x h
  · exact (axis B i).undo x h

theorem both [Finite C] {a : Axis C} {s : C → ℤ} (rule : Signs a s)
    (unmarked : ∀ x, s x ≠ 0) (x : C) : a.f x ≠ x ∧ a.b x ≠ x := by
  refine ⟨(rule.closed unmarked).2 x, ?_⟩
  intro e
  obtain ⟨w, path⟩ := a.finish x e
  obtain ⟨i, hi, _⟩ := rule.uniqueZero path
  exact unmarked _ hi

theorem fullOfNoZero [Finite C] {B : Board C} {s : C → ℤ}
    (h : Signs B.h s) (v : Signs B.v (fun x => -s x))
    (unmarked : ∀ x, s x ≠ 0) : Full B := by
  rintro x ⟨a, i⟩
  have hv := both v (fun y => neg_ne_zero.mpr (unmarked y)) x
  have hh := both h unmarked x
  cases a <;> cases i
  · exact hh.2
  · exact hh.1
  · exact hv.2
  · exact hv.1

/- Four real directions give 2n undirected edges. Only the following
   consequences of an oriented plane drawing are used. -/
structure Faces [Fintype C] (B : Board C) where
  count : ℕ
  nextDart : C × Dir → C × Dir
  advance : ∀ d, (nextDart d).1 = step B d.1 d.2
  turn : ∀ d, (nextDart d).2 ≠ rev d.2
  label : C × Dir → Fin count
  choose : Fin count → C × Dir
  chosen : ∀ i, label (choose i) = i
  same : ∀ d, label (nextDart d) = label d
  euler : Fintype.card C + count = 2 * Fintype.card C + 2

variable [Fintype C] {B : Board C}

theorem short (p : Faces B) (full : Full B) (sep : Separate B) (tri : NoTriangle B)
    (d : C × Dir) (k : ℕ) (lo : 0 < k) (hi : k < 4) : p.nextDart^[k] d ≠ d := by
  let a := p.nextDart d
  let b := p.nextDart a
  have A : a.1 = step B d.1 d.2 := p.advance d
  have back : step B a.1 (rev d.2) = d.1 := by rw [A, undo _ _ (full _ _)]
  have B' : b.1 = step B a.1 a.2 := p.advance a
  have cases : k = 1 ∨ k = 2 ∨ k = 3 := by omega
  intro ret
  have he := congrArg Prod.fst ret
  rcases cases with rfl | rfl | rfl
  · change a.1 = d.1 at he
    exact full _ _ (A.symm.trans he)
  · change b.1 = d.1 at he
    exact p.turn d (sep a.1 _ _ (full _ _) (full _ _)
      (B'.symm.trans (he.trans back.symm)))
  · change (p.nextDart b).1 = d.1 at he
    have fail := tri a.1 a.2 b.2 (rev d.2) (full _ _) (full _ _) (full _ _)
    rw [← B', ← p.advance b, back] at fail
    exact fail he

theorem obstruction (p : Faces B) (full : Full B) (sep : Separate B)
    (tri : NoTriangle B) : False := by
  have first (d : C × Dir) (i j : ℕ) (lt : i < j) (hj : j < 4)
      (eq : p.nextDart^[i] d = p.nextDart^[j] d) : False := by
    apply short p full sep tri (p.nextDart^[i] d) (j-i) (by omega) (by omega)
    rw [← iterate_add_apply, Nat.sub_add_cancel lt.le, eq]
  have keep (d : C × Dir) (i : ℕ) : p.label (p.nextDart^[i] d) = p.label d := by
    induction i with
    | zero => rfl
    | succ i ih => rw [iterate_succ_apply', p.same, ih]
  let place (x : Fin p.count × Fin 4) := p.nextDart^[x.2.val] (p.choose x.1)
  have inj : Injective place := by
    rintro ⟨u, i⟩ ⟨v, j⟩ e
    change p.nextDart^[i.val] (p.choose u) = p.nextDart^[j.val] (p.choose v) at e
    have h := congrArg p.label e
    rw [keep, keep, p.chosen, p.chosen] at h
    subst v
    rcases lt_trichotomy i.val j.val with l | eq | g
    · exact (first _ _ _ l j.isLt e).elim
    · rw [Fin.ext eq]
    · exact (first _ _ _ g i.isLt e.symm).elim
  have n := Fintype.card_le_of_injective place inj
  simp only [Dir, Fintype.card_prod, Fintype.card_fin, Fintype.card_bool] at n
  have h := p.euler
  omega

theorem planarSquare {s : C → ℤ}
    (h : Signs B.h s) (v : Signs B.v (fun x => -s x)) (sep : Separate B)
    (tri : NoTriangle B) (plane : Full B → Nonempty (Faces B)) :
    ∃ w, Fintype.card C = (w+1)^2 := by
  apply squareOfSigns B s h v
  by_contra none
  have full := fullOfNoZero h v (fun x e => none ⟨x, e⟩)
  obtain ⟨p⟩ := plane full
  exact obstruction p full sep tri

#print axioms fullOfNoZero
#print axioms short
#print axioms obstruction
#print axioms planarSquare
end PlanarClock
