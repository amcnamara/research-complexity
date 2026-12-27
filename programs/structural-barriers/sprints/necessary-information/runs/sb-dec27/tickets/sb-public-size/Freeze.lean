import Mathlib.Algebra.Module.Pi
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators

/-! Conditional affine evaluations. Instantiate the scalar ring with the
binary field. Neither the intercept nor the slope is shared in advance.
The receiver substitutes any completion agreeing outside the chosen group. -/

noncomputable section
open Finset
open scoped Classical BigOperators
namespace Freeze

variable {U X K I : Type} [CommRing K] [AddCommGroup X] [Module K X]

def mix (G : Set U) (a z : U → X) (u : U) : X := if u ∈ G then z u else a u
def base (G : Set U) (c : (U → X) → K) (a : U → X) : K := c (mix G a 0)

def part (G : Set U) (c : (U → X) → K) (a z : U → X) : K :=
  c (mix G a z) - base G c a

def good (G : Set U) (c : (U → X) → K) : Prop :=
  ∀ (a z x : U → X) (t : K), part G c a (z + t • x) =
      part G c a z + t * part G c a x

omit [Module K X] [AddCommGroup X] in
lemma congrMix (G : Set U) {a d z y : U → X}
    (out : ∀ u, u ∉ G → d u = a u) (inside : ∀ u, u ∈ G → y u = z u) :
    mix G d y = mix G a z := by
  funext u
  by_cases h : u ∈ G
  · simp [mix, h, inside u h]
  · simp [mix, h, out u h]

theorem recover {G : Set U} {c : (U → X) → K} (aff : good G c)
    (a d z y : U → X) (t : K) (out : ∀ u, u ∉ G → d u = a u)
    (inside : ∀ u, u ∈ G → y u = (z + t • a) u) :
    part G c d y - part G c a z + t * base G c d = t * c a := by
  have bas : base G c d = base G c a := by
    unfold base
    rw [congrMix G out (y := 0) (z := 0) (fun _ _ => rfl)]
  have eq : part G c d y = part G c a (z + t • a) := by
    unfold part
    rw [congrMix G out inside, bas]
  have same : mix G a a = a := by funext u; simp [mix]
  rw [eq, aff, add_sub_cancel_left, bas, ← mul_add]
  unfold part
  rw [sub_add_cancel, same]

/-- The sender transmits one aggregate. The other two sums are computed
from the receiver's completions, corrected evaluations and selectors. -/
theorem aggregate [Fintype I] {G : Set U} {c : (U → X) → K} (aff : good G c)
    (a d z y : I → U → X) (t : I → K)
    (out : ∀ i u, u ∉ G → d i u = a i u)
    (inside : ∀ i u, u ∈ G → y i u = (z i + t i • a i) u) :
    (∑ i, part G c (d i) (y i)) - (∑ i, part G c (a i) (z i)) +
        (∑ i, t i * base G c (d i)) = ∑ i, t i * c (a i) := by
  rw [← sum_sub_distrib, ← sum_add_distrib]
  exact sum_congr rfl fun i _ => recover aff _ _ _ _ _ (out i) (inside i)

#print axioms recover
#print axioms aggregate
end Freeze
