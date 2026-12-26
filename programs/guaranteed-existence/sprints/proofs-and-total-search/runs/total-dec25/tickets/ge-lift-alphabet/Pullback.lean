import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Field.Defs
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Abel

/-!
A local substitution need not be injective or preserve the uniform measure.
For each test it is enough to expose some coordinates in each of two independent
source words. The selected coordinates may differ from one test to the next.
-/
namespace LocalPullback
open Finset

variable {K X Y A B : Type*} [Field K] [Fintype X] [Fintype Y]
  [Fintype A] [Fintype B] [DecidableEq A] [DecidableEq B]

def mass (p : X → K) (a : X → A) (u : A) : K :=
  ∑ x, if a x = u then p x else 0

theorem groupMass (p : X → K) (a : X → A) (g : A → K) :
    ∑ u, mass p a u * g u = ∑ x, p x * g (a x) := by
  simp_rw [mass, sum_mul]
  rw [sum_comm]
  simp

theorem cells (p : X → K) (t : Y → K) (a : X → A) (b : Y → B) (v : A → B → K)
    (kill : ∀ u w, v u w ≠ 0 → mass p a u = 0 ∨ mass t b w = 0) :
    ∑ x, p x * ∑ y, t y * v (a x) (b y) = 0 := by
  rw [← groupMass p a (fun u => ∑ y, t y * v u (b y))]
  apply sum_eq_zero
  intro u _
  rw [← groupMass t b (v u), mul_sum]
  apply sum_eq_zero
  intro w _
  by_cases h : v u w = 0
  · simp [h]
  rcases kill u w h with hp | ht
  · rw [hp, zero_mul]
  · rw [ht, zero_mul, mul_zero]

variable {Z I : Type*} [Fintype I]

/-- In the application, I indexes arbitrary proposed refinements below
the width cutoff. A i and B i are the exposed subassignments for test i. -/
theorem noIdentity {L R : I → Type*} [∀ i, Fintype (L i)] [∀ i, Fintype (R i)]
    [∀ i, DecidableEq (L i)] [∀ i, DecidableEq (R i)]
    (p : X → K) (t : Y → K) (hp : ∑ x, p x = 1) (ht : ∑ y, t y = 1)
    (f : X → Y → Z) (test : I → Z → K) (a : ∀ i, X → L i) (b : ∀ i, Y → R i)
    (v : ∀ i, L i → R i → K)
    (locality : ∀ i x y, test i (f x y) = v i (a i x) (b i y))
    (kill : ∀ i u w, v i u w ≠ 0 → mass p (a i) u = 0 ∨ mass t (b i) w = 0)
    (c : I → K) : ¬ ∀ z, ∑ i, test i z * c i = 1 := by
  intro cert
  have h : ∑ x, p x * ∑ y, t y * ∑ i, test i (f x y) * c i = 1 := by
    simp_rw [cert, mul_one, ht, mul_one, hp]
  have inner (x : X) :
      ∑ y, t y * ∑ i, test i (f x y) * c i =
      ∑ i, (∑ y, t y * v i (a i x) (b i y)) * c i := by
    simp_rw [mul_sum, locality, sum_mul, mul_assoc]
    rw [sum_comm]
  simp_rw [inner, mul_sum] at h
  rw [sum_comm] at h
  have hz (i : I) :
      ∑ x, p x * ((∑ y, t y * v i (a i x) (b i y)) * c i) = 0 := by
    simp_rw [← mul_assoc]
    rw [← sum_mul, cells p t (a i) (b i) (v i) (kill i), zero_mul]
  simp_rw [hz, sum_const_zero] at h
  exact zero_ne_one h

/-- The external parity at one clique is zero under the local source checks.
I indexes pigeons anchored here. 'incoming' sums the other pigeon incidences.
'rest' sums the non-anchor bits of each anchored pigeon. 'chargeBits' sums
all incident source parity bits. Every sum in this lemma is modulo two. -/
theorem vacancyParity (vac incoming chargeBits : ZMod 2) (anchor rest : I → ZMod 2)
    (hole : vac + incoming + ∑ i, anchor i = 1)
    (pigeons : ∀ i, anchor i + rest i = 1)
    (parity : chargeBits + ∑ _ : I, (1 : ZMod 2) = 1) :
    vac + (incoming + ∑ i, rest i) + chargeBits = 0 := by
  have h : (∑ i, anchor i) + (∑ i, rest i) = ∑ _ : I, (1 : ZMod 2) := by
    rw [← sum_add_distrib]
    exact sum_congr rfl (fun i _ => pigeons i)
  have combine : vac + incoming = (∑ i, rest i) + chargeBits := by
    have e := hole.trans parity.symm
    rw [← h] at e
    apply add_right_cancel (b := ∑ i, anchor i)
    rw [e]
    abel
  have dup : ∀ x : ZMod 2, x + x = 0 := by decide
  calc
    _ = (vac + incoming) + ((∑ i, rest i) + chargeBits) := by abel
    _ = 0 := by rw [combine, dup]

#print axioms vacancyParity
#print axioms cells
#print axioms noIdentity
end LocalPullback
