import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Finset.Powerset

namespace LocalSum
open Finset
variable {X : Type} [DecidableEq X]
abbrev Score (X : Type) := Finset X → ℝ

/-- One node sums a portion (including its constant) and groups indexed by
    the exact, nonempty intersections I. Each group selects one child at
    the assignment W ∩ I. All assignment children are in the trace. -/
inductive Trace (E R : Finset X) : Score X → Finset X → Score X → Prop where
  | node (P B : Score X) (Z : Finset X) (groups : Finset (Finset X)) (level : ℝ)
      (child table : Finset X → Finset X → Score X)
      (eq : ∀ W, P W = B W + ∑ i ∈ groups, child i (W ∩ i) W)
      (inc : ∀ i ∈ groups, ∀ a b, a ⊆ b → b ⊆ i → ∀ W, child i a W ≤ child i b W)
      (upper : B E ≤ level) (lower : ∀ W, R ⊆ W → level ≤ B W)
      (part : ∀ i ∈ groups, i ⊆ Z)
      (rest : ∀ i ∈ groups, ∀ a ⊆ i, Trace E R (child i a) Z (table i a)) :
      Trace E R P Z (fun Y => level + ∑ i ∈ groups, table i (Y ∩ i) Y)

variable {E R Z N Y : Finset X} {P T : Score X} {x : X} {b : ℝ}

/-- Identical cover assignments suffice on the witness. -/
theorem sparse (tr : Trace E R P Z T) (agree : ∀ z ∈ Z, z ∈ Y ↔ z ∈ E) :
    P E ≤ T Y := by
  induction tr with
  | node P B Z groups level child table eq inc upper lower part rest ih =>
    rw [eq E]
    apply add_le_add upper
    apply sum_le_sum
    intro i hi
    have same : Y ∩ i = E ∩ i := by
      ext v
      simp only [mem_inter]
      exact ⟨fun h => ⟨(agree v (part i hi h.2)).mp h.1,h.2⟩,
        fun h => ⟨(agree v (part i hi h.2)).mpr h.1,h.2⟩⟩
    rw [same]
    exact ih i hi _ inter_subset_right agree

/-- Keep the full background in the child. Increase its assignment
    using the true child score, without comparing child tables. -/
theorem pay (tr : Trace E R P Z T) (back : R ⊆ N) (sub : Y ⊆ N) : T Y ≤ P N := by
  induction tr with
  | node P B Z groups level child table eq inc upper lower part rest ih =>
    rw [eq N]
    apply add_le_add (lower N back)
    apply sum_le_sum
    intro i hi
    have incl : Y ∩ i ⊆ N ∩ i := by
      intro v hv
      obtain ⟨a,c⟩ := mem_inter.mp hv
      exact mem_inter.mpr ⟨sub a,c⟩
    exact (ih i hi (Y ∩ i) inter_subset_right).trans
      (inc i hi _ _ incl inter_subset_right N)

noncomputable def envelope (T : Score X) (S : Finset X) : ℝ :=
  S.powerset.sup' (powerset_nonempty S) T

omit [DecidableEq X] in
theorem rising (T : Score X) : Monotone (envelope T) := by
  intro a c sub
  apply sup'_le
  intro y hy
  exact le_sup' T (mem_powerset.mpr (Subset.trans (mem_powerset.mp hy) sub))

theorem bounds (tr : Trace E R P Z T) (back : R ⊆ N) :
    P E ≤ envelope T (E ∩ Z) ∧ envelope T (N ∩ Z) ≤ P N := by
  constructor
  · apply le_sup'_of_le T (mem_powerset.mpr (Subset.refl _))
    apply sparse tr
    intro v hv
    simp [hv]
  · apply sup'_le
    intro y hy
    exact pay tr back (Subset.trans (mem_powerset.mp hy) inter_subset_left)

/-- Conditions established prior to choosing the common loser. -/
def Good (E R : Finset X) (x : X) (P : Score X) (b : ℝ) : Prop :=
  ∃ Z T, Trace E R P Z T ∧
    ((∃ p ∈ Z, p ≠ x ∧ b ≤ envelope T {p} ∧ P (E.erase p) < b) ∨
     (x ∈ Z → E ∩ Z ⊆ {x} ∧
       (b ≤ P R ∨ envelope T {x} < b ∨
        ∃ v ∈ Z, v ∈ R ∧ envelope T {x} ≤ envelope T {v})))

theorem keep (mono : Monotone P) (back : R ⊆ N)
    (hole : ∀ v ∈ E, v ≠ x → v ∈ N)
    (ok : Good E R x P b) (yes : b ≤ P E) : b ≤ P N := by
  obtain ⟨Z,T,tr,alt⟩ := ok
  obtain ⟨up,lo⟩ := bounds tr back
  have paid {v} (hz : v ∈ Z) (hn : v ∈ N) : envelope T {v} ≤ P N :=
    (rising T (singleton_subset_iff.mpr (mem_inter.mpr ⟨hn,hz⟩))).trans lo
  rcases alt with ⟨p,hp,ne,enough,off⟩ | loc
  · have hit : p ∈ E := by
      by_contra no
      rw [erase_eq_of_not_mem no] at off
      exact False.elim (not_lt_of_ge yes off)
    exact enough.trans (paid hp (hole p hit ne))
  by_cases hz : x ∈ Z
  · obtain ⟨solo,other⟩ := loc hz
    have le := (yes.trans up).trans (rising T solo)
    rcases other with force | high | ⟨v,hv,hr,ge⟩
    · exact force.trans (mono back)
    · exact False.elim (not_lt_of_ge le high)
    · exact le.trans (ge.trans (paid hv (back hr)))
  have rem : E ∩ Z ⊆ N ∩ Z := by
    intro v hv
    obtain ⟨hit,hz'⟩ := mem_inter.mp hv
    have ne : v ≠ x := fun eq => hz (eq ▸ hz')
    exact mem_inter.mpr ⟨hole v hit ne,hz'⟩
  exact (yes.trans up).trans ((rising T rem).trans lo)

#print axioms sparse
#print axioms pay
#print axioms rising
#print axioms bounds
#print axioms keep
end LocalSum
