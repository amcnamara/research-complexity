import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.Field.ZMod
import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Data.Fintype.BigOperators

/-!
The source is the graph of retained edges, including isolated vertices.
A selected edge contributes one unit to the boundary at each end.
The dual extension argument specializes the separation proof of
l2-escape/AffineCover.lean to those columns.
-/

namespace CubicEdits
open Finset

abbrev Bit := ZMod 2

section Source

variable {V E : Type} [Fintype V] [Fintype E] [DecidableEq V]

def unitAt (v : V) : V → Bit := fun w => if v = w then 1 else 0

def boundary (l r : E → V) : (E → Bit) →ₗ[Bit] (V → Bit) where
  toFun x := ∑ e, x e • (unitAt (l e) + unitAt (r e))
  map_add' x y := by simp only [Pi.add_apply, add_smul, sum_add_distrib]
  map_smul' a x := by simp [smul_sum, mul_smul]

omit [Fintype V] in
theorem boundary_at (l r : E → V) (x : E → Bit) (w : V) :
    boundary l r x w =
      ∑ e, ((if l e = w then x e else 0) + (if r e = w then x e else 0)) := by
  simp [boundary, Finset.sum_apply, unitAt, mul_add, mul_ite]

/-- An odd-weight coloring constant across every retained edge exists
exactly when no single selection gives odd degree at every vertex. -/
theorem odd_cut_iff (l r : E → V) :
    (∃ z : V → Bit, (∑ v, z v) = 1 ∧ ∀ e, z (l e) = z (r e)) ↔
    ¬ ∃ x : E → Bit, boundary l r x = fun _ => 1 := by
  classical
  constructor
  · rintro ⟨z, hz, agree⟩ ⟨x, hx⟩
    let φ : (V → Bit) →ₗ[Bit] Bit := {
      toFun := fun y => ∑ v, y v * z v
      map_add' := fun a b => by simp [add_mul, sum_add_distrib]
      map_smul' := fun a b => by simp [mul_sum, mul_assoc]
    }
    have zero (e : E) : φ (unitAt (l e) + unitAt (r e)) = 0 := by
      rw [map_add]
      simp [φ, unitAt, ite_mul, agree]
      exact (show ∀ a : Bit, a + a = 0 by decide) _
    have both : φ (boundary l r x) = 1 := by rw [hx]; simpa [φ] using hz
    change φ (∑ e, x e • (unitAt (l e) + unitAt (r e))) = 1 at both
    simp only [map_sum, map_smul, zero, smul_zero, sum_const_zero] at both
    exact zero_ne_one both
  · intro bad
    have h : (fun _ : V => (1 : Bit)) ∉ LinearMap.range (boundary l r) := bad
    obtain ⟨φ, hn, hz⟩ := Submodule.exists_dual_map_eq_bot_of_nmem h inferInstance
    refine ⟨fun v => φ (unitAt v), ?_, ?_⟩
    · rw [← map_sum]
      have ones : (∑ v : V, unitAt v) = fun _ => 1 := by
        funext w
        simp [Finset.sum_apply, unitAt]
      rw [ones]
      exact (show ∀ a : Bit, a ≠ 0 → a = 1 by decide) _ hn
    · intro e
      have hc : unitAt (l e) + unitAt (r e) ∈ LinearMap.range (boundary l r) := by
        refine ⟨fun i => if i = e then 1 else 0, ?_⟩
        simp [boundary, ite_smul, sum_add_distrib]
      have hh : φ (unitAt (l e) + unitAt (r e)) ∈
          (LinearMap.range (boundary l r)).map φ := ⟨_, hc, rfl⟩
      rw [hz, Submodule.mem_bot, map_add] at hh
      exact (show ∀ a b : Bit, a + b = 0 → a = b by decide) _ _ hh

end Source

section Rows

/-- Port order: outside, next cycle edge, previous cycle edge. -/
def split (a b c : Bool) : Bool :=
  (!a && !b && !c) || (a && b && !c) || (a && !b && c)

def equal (a b c : Bool) : Bool := (a == b) && (b == c)

def even (a b c : Bool) : Bool := !(a ^^ b ^^ c)

def holds (s t u a b c : Bool) : Bool := even (s && a) (t && b) (u && c)

def live (row : Bool → Bool → Bool → Bool) (s t u : Bool) : Prop :=
  (s || t || u) = true ∧ ∀ a b c, row a b c = true → holds s t u a b c = true

theorem sum_triangle : ∀ a b c : Bool,
    (∃ i j k, split a i k = true ∧ split b j i = true ∧ split c k j = true) ↔
    even a b c = true := by decide

theorem forced_sum : ∀ s t u, live split s t u ↔ s = true ∧ t = true ∧ u = true := by
  unfold live
  decide

theorem copy_triangle : ∀ a b c : Bool,
    (∃ i j k, equal a i k = true ∧ equal b j i = true ∧ equal c k j = true) ↔
    equal a b c = true := by decide

theorem copy_masks : ∀ a b c : Bool,
    (∃ i j k, live equal a i k ∧ live equal b j i ∧ live equal c k j) ↔
    even a b c = true := by
  unfold live
  decide

/-- Both rows read the deletion bit x in the same polarity. -/
def rise (x a b c : Bool) : Bool := !c && ((a == b) || (x && !a && b))
def fall (x a b c : Bool) : Bool := !c && ((a == b) || (x && a && !b))

theorem switches : ∀ x a b : Bool,
    (∃ j, rise x a j false = true ∧ fall x j b false = true) ↔
    x = true ∨ a = b := by decide

theorem switch_masks : ∀ x f : Bool,
    (live (rise x) f f true ∧ live (fall x) f f true) ↔
    x = false ∨ f = false := by
  unfold live
  decide

abbrev Row := Bool → Bool → Bool → Bool

def count (row : Row) : Nat :=
  (row false false false).toNat + (row false false true).toNat +
  (row false true false).toNat + (row false true true).toNat +
  (row true false false).toNat + (row true false true).toNat +
  (row true true false).toNat + (row true true true).toNat

def pin (a b c : Bool) : Bool := a && (b == c)
def unused (a b c : Bool) : Bool := !c && (a == b)
def free (_a b c : Bool) : Bool := !b && !c

theorem row_sizes : count split = 3 ∧ count equal = 2 ∧ count pin = 2 ∧
    count unused = 2 ∧ count free = 2 ∧
    ∀ x : Bool, count (rise x) = 2 + x.toNat ∧ count (fall x) = 2 + x.toNat := by
  decide

def law (s t u r a b c : Bool) : Bool :=
  (((s && a) ^^ (t && b) ^^ (u && c)) == r)

theorem padding :
    (∀ a b c, pin a b c = true → law true true true true a b c = true) ∧
    live unused true true true ∧ (∀ f, live unused f f true) := by
  unfold live
  decide

theorem four_ports : ∀ s t u r, (s || t || u) = true → count (law s t u r) = 4 := by
  decide

def readBit (p s a : Bool) : Bool := p ^^ (s && a)

theorem correction : ∀ p q h s t u r charge : Bool,
    (p ^^ q ^^ h) = (charge ^^ r) →
    ∀ a b c, ((readBit p s a ^^ readBit q t b ^^ readBit h u c) == charge) =
      law s t u r a b c := by
  decide

/-- The same offset and slope are used at both ends of an edge. Given the
boundary correction, actual tables have four ports at every vertex and
retain the required row with one or two deletions. -/
theorem table_cover {W I : Type} (i j k : W → I) (s p : I → Bool)
    (r charge : W → Bool) (rows : W → Row)
    (corr : ∀ w, (p (i w) ^^ p (j w) ^^ p (k w)) = (charge w ^^ r w))
    (nz : ∀ w, (s (i w) || s (j w) || s (k w)) = true)
    (keep : ∀ w a b c, rows w a b c = true →
        law (s (i w)) (s (j w)) (s (k w)) (r w) a b c = true)
    (sz : ∀ w, count (rows w) = 2 ∨ count (rows w) = 3) :
    ∃ B : I → Bool → Bool, ∀ w,
      let raw : Row := fun a b c => ((B (i w) a ^^ B (j w) b ^^ B (k w) c) == charge w)
      count raw = 4 ∧ (count raw - count (rows w) = 1 ∨ count raw - count (rows w) = 2) ∧
      ∀ a b c, rows w a b c = true → raw a b c = true := by
  refine ⟨fun e => readBit (p e) (s e), ?_⟩
  intro w
  have h := correction _ _ _ (s (i w)) (s (j w)) (s (k w)) _ _ (corr w)
  dsimp only
  rw [show (fun a b c => ((readBit (p (i w)) (s (i w)) a ^^
       readBit (p (j w)) (s (j w)) b ^^ readBit (p (k w)) (s (k w)) c) == charge w)) =
       law (s (i w)) (s (j w)) (s (k w)) (r w) from
       funext fun a => funext fun b => funext (h a b)]
  rw [four_ports _ _ _ _ (nz w)]
  refine ⟨rfl, ?_, ?_⟩
  · rcases sz w with he | he <;> rw [he] <;> decide
  · intro a b c included
    rw [h a b c]
    exact keep w a b c included

end Rows

#print axioms boundary_at
#print axioms odd_cut_iff
#print axioms sum_triangle
#print axioms forced_sum
#print axioms copy_triangle
#print axioms copy_masks
#print axioms switches
#print axioms switch_masks
#print axioms row_sizes
#print axioms padding
#print axioms four_ports
#print axioms correction
#print axioms table_cover
end CubicEdits
