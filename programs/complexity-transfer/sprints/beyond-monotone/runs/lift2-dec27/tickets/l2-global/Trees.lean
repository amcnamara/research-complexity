import Mathlib.Algebra.Field.ZMod
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.Finsupp.LinearCombination

/-! Shared charge tree. Rows are selected by bits. Leaves are occurrences of
rows at one data coordinate or the target. The parent edge of a subtree
records a required parity; for the top vertex this is a prescribed charge. -/
namespace GlobalTrees
open Finset
abbrev F := ZMod 2

inductive Tree (I : Type)
| leaf (i : I)
| fork (l r : Tree I)

variable {I K A : Type}

def Tree.flow (s : I → F) : Tree I → F → Prop
  | .leaf i, d => s i = d
  | .fork l r, d => ∃ a b, l.flow s a ∧ r.flow s b ∧ a + b = d

def Tree.coeff [DecidableEq I] : Tree I → I → F
  | .leaf j, i => if i = j then 1 else 0
  | .fork l r, i => l.coeff i + r.coeff i

theorem Tree.flow_iff [DecidableEq I] [Fintype I] (t : Tree I) (s : I → F) (d : F) :
    t.flow s d ↔ ∑ i, s i * t.coeff i = d := by
  induction t generalizing d with
  | leaf i => simp [flow, coeff]
  | fork l r il ir =>
    simp only [flow, coeff, il, ir, mul_add, sum_add_distrib]
    simp

abbrev Forest (I K : Type) := Option K → Tree I
variable [DecidableEq I] [Fintype I] [DecidableEq K] [Fintype K]

def unitAt (k : Option K) : Option K → F := fun j => if k = j then 1 else 0

def row (D : Forest I K) (i : I) : Option K → F := fun k => (D k).coeff i

def gated (D : Forest I K) (x : I → Bool) (i : I) : Option K → F :=
  if x i then row D i else 0

def accepts (D : Forest I K) (x : I → Bool) : Prop :=
  unitAt (K := K) none ∈ Submodule.span F (Set.range (gated D x))

/- A positive span witness routes compatible selections through every tree. -/
omit [Fintype K] in
theorem positive (D : Forest I K) (x : I → Bool) (hx : accepts D x) :
    ∃ s : I → F, (∀ i, x i = false → s i = 0) ∧
      ∀ k, (D k).flow s (unitAt none k) := by
  obtain ⟨c,hc⟩ := (Submodule.mem_span_range_iff_exists_fun F).mp hx
  refine ⟨fun i => if x i then c i else 0, ?_, ?_⟩
  · intro i hi
    simp [hi]
  intro k
  rw [Tree.flow_iff, ← hc]
  simp only [sum_apply, Pi.smul_apply, smul_eq_mul]
  refine sum_congr rfl fun i _ => ?_
  cases hi : x i <;> simp [gated, hi, row]

/- A rejecting input has one column functional vanishing on every enabled row. -/
omit [Fintype I] in
theorem negative (D : Forest I K) (x : I → Bool) (hx : ¬ accepts D x) :
    ∃ b : Option K → F, b none = 1 ∧
      ∀ i, x i = true → ∑ k, (D k).coeff i * b k = 0 := by
  let W := Submodule.span F (Set.range (gated D x))
  have out : unitAt (K := K) none ∉ W := hx
  obtain ⟨φ,hφ,bot⟩ := Submodule.exists_dual_map_eq_bot_of_nmem out inferInstance
  refine ⟨fun k => φ (unitAt k) / φ (unitAt none), div_self hφ, ?_⟩
  intro i hi
  have hw : row D i ∈ W := Submodule.subset_span ⟨i, by simp [gated, hi]⟩
  have zero : φ (row D i) = 0 := by
    have h : φ (row D i) ∈ W.map φ := ⟨_,hw,rfl⟩
    simpa [bot] using h
  have expand : ∑ k, (D k).coeff i • unitAt k = row D i := by
    funext j
    simp [unitAt, sum_apply, row]
  rw [← expand, map_sum] at zero
  simp only [map_smul, smul_eq_mul] at zero
  simp only [div_eq_mul_inv, ← mul_assoc, ← Finset.sum_mul, zero, zero_mul]

variable [Fintype A] [DecidableEq A]

/-- The charge tree S links the charge subtrees of the separate blocks.
For data labels the two root trees join through an edge of equal value
on both sides, represented here by a fork of demand zero. -/
def RowOK (D : Forest I K) (S : Tree A) (x : A → I → Bool) : Prop :=
  ∃ (s : A → I → F) (d : A → F),
    (∀ a i, x a i = false → s a i = 0) ∧
    (∀ a k, (D k).flow (s a) (d a * unitAt none k)) ∧
    S.flow d 1

def ColOK (D : Forest I K) (x : A → I → Bool) : Prop :=
  ∃ b : A → Option K → F, (∀ a, b a none = 1) ∧
    ∀ a i, x a i = true → ∑ k, (D k).coeff i * b a k = 0

omit [Fintype K] in
theorem packedRow (D : Forest I K) (S : Tree A) (hS : ∀ a, S.coeff a = 1)
    (x : A → I → Bool) (yes : ∃ a, accepts D (x a)) : RowOK D S x := by
  obtain ⟨a,ha⟩ := yes
  obtain ⟨s,hs,flow⟩ := positive D (x a) ha
  refine ⟨fun j => if j = a then s else 0, fun j => if j = a then 1 else 0,
    ?_, ?_, ?_⟩
  · intro j i h
    by_cases he : j = a
    · subst j
      simpa using hs i h
    · simp [he]
  · intro j k
    by_cases he : j = a
    · simp [he, flow]
    · simp [Tree.flow_iff, he]
  · simp [Tree.flow_iff, hS]

omit [Fintype I] [Fintype A] [DecidableEq A] in
theorem packedColumn (D : Forest I K) (x : A → I → Bool)
    (no : ¬ ∃ a, accepts D (x a)) : ColOK D x := by
  have cols := fun a => negative D (x a) (fun h => no ⟨a,h⟩)
  choose b hb using cols
  exact ⟨b, fun a => (hb a).1, fun a => (hb a).2⟩

/-- All incident labels agree at a tree vertex. Multiplying the tuple
by the label bit preserves the equation for either possible charge. -/
theorem treeVertex {E : Type} [Fintype E] (t : E → F) (label charge : F)
    (h : ∑ e, t e = charge) (hroot : charge = 0 ∨ label = 1) :
    ∑ e, t e * label = charge := by
  rw [← sum_mul, h]
  rcases hroot with rfl | rfl <;> simp

/-- Conditional on realizing the two local certificate types at the host. -/
theorem exactOR (D : Forest I K) (S : Tree A) (hS : ∀ a, S.coeff a = 1)
    (f : (A → I → Bool) → Bool)
    (yes : ∀ x, RowOK D S x → f x = true)
    (no : ∀ x, ColOK D x → f x = false) (x : A → I → Bool) :
    f x = true ↔ ∃ a, accepts D (x a) := by
  constructor
  · intro h
    by_contra bad
    exact Bool.false_ne_true ((no x (packedColumn D x bad)).symm.trans h)
  · intro h
    exact yes x (packedRow D S hS x h)

#print axioms Tree.flow_iff
#print axioms positive
#print axioms negative
#print axioms packedRow
#print axioms packedColumn
#print axioms treeVertex
#print axioms exactOR
end GlobalTrees
