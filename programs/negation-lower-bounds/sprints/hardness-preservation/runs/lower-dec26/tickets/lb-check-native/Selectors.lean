import Std

/- A separate vertex construction for the native matching-to-clique step.
   This file treats the core, before the universal vertices and isolates. -/
namespace NativeCheck.Selectors

/-- No part is missed by an injective choice of n parts from n. -/
theorem full {n : Nat} (f : Fin n → Fin n)
    (inj : ∀ i j, f i = f j → i = j) (y : Fin n) : ∃ i, f i = y := by
  induction n with
  | zero => exact Fin.elim0 y
  | succ n ih =>
    by_cases hit : f 0 = y
    · exact ⟨0, hit⟩
    let cut (z : Fin (n+1)) (hz : z ≠ f 0) : Fin n :=
      ⟨if z.val < (f 0).val then z.val else z.val - 1, by split <;> omega⟩
    have unique (a b : Fin (n+1)) (ha : a ≠ f 0) (hb : b ≠ f 0)
        (e : cut a ha = cut b hb) : a = b := by
      have := congrArg Fin.val e
      simp only [cut] at this
      split at this <;> split at this <;> omega
    have avoid (i : Fin n) : f i.succ ≠ f 0 := fun e => i.succ_ne_zero (inj _ _ e)
    let g := fun i : Fin n => cut (f i.succ) (avoid i)
    have gi : ∀ i j, g i = g j → i = j :=
      fun i j e => Fin.succ_inj.mp (inj _ _ (unique _ _ (avoid i) (avoid j) e))
    obtain ⟨i, e⟩ := ih g gi (cut y (Ne.symm hit))
    exact ⟨i.succ, unique _ _ (avoid i) (Ne.symm hit) e⟩

inductive Vertex (G J : Type) (h : Nat) where
  | slot (a : G) (i : Fin h) (b : Fin 3)
  | selector (j : J)

variable {G J : Type} {h : Nat}
abbrev Host (h : Nat) := Fin h → Fin 3 → Option (Fin h)
abbrev Flags (G J : Type) (h : Nat) := G → J → Fin h → Fin 3 → Bool

def part : Vertex G J h → Fin (h+1)
  | .slot _ i _ => i.succ
  | .selector _ => 0

def edge (r : Host h) (x : Flags G J h) : Vertex G J h → Vertex G J h → Prop
  | .slot a i b, .slot a' i' b' =>
    a = a' ∧ i ≠ i' ∧ r i b ≠ r i' b' ∧ r i b ≠ none ∧ r i' b' ≠ none
  | .slot a i b, .selector j | .selector j, .slot a i b =>
    r i b ≠ none ∧ x a j i b = true
  | .selector _, .selector _ => False

def certificate (r : Host h) (flags : Fin h → Fin 3 → Bool) :=
  ∃ b : Fin h → Fin 3, (∀ i, r i (b i) ≠ none ∧ flags i (b i) = true) ∧
    ∀ i l, i ≠ l → r i (b i) ≠ r l (b l)

theorem different {r : Host h} {x : Flags G J h} {u v : Vertex G J h}
    (he : edge r x u v) : part u ≠ part v := by
  cases u <;> cases v <;> simp [edge, part] at he ⊢
  · exact he.2.1
  · exact Fin.succ_ne_zero _
  · exact Ne.symm (Fin.succ_ne_zero _)

/-- A complete ordered selection of h+1 vertices uses just one copy. -/
theorem exactCore (hp : 0 < h) (r : Host h) (x : Flags G J h) :
    (∃ f : Fin (h+1) → Vertex G J h, ∀ i l, i ≠ l → edge r x (f i) (f l)) ↔
    ∃ a j, certificate r (x a j) := by
  constructor
  · rintro ⟨f, edges⟩
    have inj : ∀ i l, part (f i) = part (f l) → i = l := by
      intro i l e
      exact Classical.byContradiction fun ne => different (edges i l ne) e
    obtain ⟨index, tag⟩ := Classical.skolem.mp (full (fun i => part (f i)) inj)
    let v := f ∘ index
    have same : ∀ i, part (v i) = i := tag
    have adjacent (i l : Fin (h+1)) (ne : i ≠ l) : edge r x (v i) (v l) := by
      apply edges
      intro eq
      exact ne ((tag i).symm.trans ((congrArg (fun b => part (f b)) eq).trans (tag l)))
    have marker : ∃ j, v 0 = .selector j := by
      have e := same 0
      cases hv : v 0 with
      | selector j => exact ⟨j, rfl⟩
      | slot a i b =>
        rw [hv] at e
        exact False.elim (i.succ_ne_zero e)
    obtain ⟨j, hj⟩ := marker
    have rows (i : Fin h) : ∃ p : G × Fin 3, v i.succ = .slot p.1 i p.2 := by
      have e := same i.succ
      cases hv : v i.succ with
      | selector j =>
        rw [hv] at e
        exact False.elim (i.succ_ne_zero e.symm)
      | slot a l b =>
        simp only [hv, part, Fin.succ_inj] at e
        subst l
        exact ⟨(a,b), rfl⟩
    obtain ⟨p, slots⟩ := Classical.skolem.mp rows
    have pair (i l : Fin h) (ne : i ≠ l) :
        (p i).1 = (p l).1 ∧ r i (p i).2 ≠ r l (p l).2 := by
      have e := adjacent i.succ l.succ (fun eq => ne (Fin.succ_inj.mp eq))
      rw [slots, slots] at e
      exact ⟨e.1, e.2.2.1⟩
    let base : Fin h := ⟨0, hp⟩
    refine ⟨(p base).1, j, fun i => (p i).2, ?_, fun i l ne => (pair i l ne).2⟩
    intro i
    have e := adjacent i.succ 0 i.succ_ne_zero
    rw [slots, hj] at e
    have group : (p base).1 = (p i).1 := by
      by_cases eq : base = i
      · rw [eq]
      · exact (pair base i eq).1
    rw [group]
    exact e
  · rintro ⟨a, j, b, ok, distinct⟩
    refine ⟨Fin.cases (motive := fun _ => Vertex G J h) (.selector j)
      (fun i => .slot a i (b i)), ?_⟩
    intro i l ne
    cases i using Fin.cases <;> cases l using Fin.cases with
    | zero => first | exact False.elim (ne rfl) | exact ok _
    | succ l =>
      first
      | exact ok l
      | exact ⟨rfl, fun e => ne (congrArg Fin.succ e),
          distinct _ _ (fun e => ne (congrArg Fin.succ e)), (ok _).1, (ok _).1⟩

#print axioms full
#print axioms exactCore

end NativeCheck.Selectors
