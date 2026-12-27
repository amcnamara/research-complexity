import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.BigOperators

/- Fix all randomness other than m independent square indices.
An exposure reports *every* position of the chosen square. An order may
depend on the reports so far. Pad it to a permutation after stopping. -/
namespace ProbeExposure

open Finset

variable {M m : ℕ}
abbrev Word (m M : ℕ) := Fin m → Fin M
abbrev Order (m M : ℕ) := Word m M → Equiv.Perm (Fin M)

/-- The next square is determined by the previous incidence reports. -/
def Adaptive (o : Order m M) : Prop :=
  ∀ x y k, (∀ j, j < k → ∀ i, (x i = o x j ↔ y i = o y j)) →
    o x k = o y k

def ranks (o : Order m M) (x : Word m M) : Word m M :=
  fun i => (o x).symm (x i)

/-- A uniform word of indices becomes a uniform word of exposure ranks,
even for a data-dependent order and repeated indices. -/
theorem permutes {o : Order m M} (ha : Adaptive o) :
    Function.Bijective (ranks o) := by
  rw [Fintype.bijective_iff_injective_and_card]
  refine ⟨?_, rfl⟩
  intro x y hr
  have eo : o x = o y := by
    apply Equiv.ext
    intro k
    apply ha x y k
    intro j _ i
    rw [← Equiv.symm_apply_eq, ← Equiv.symm_apply_eq]
    exact iff_of_eq (congrArg (fun z => z i = j) hr)
  funext i
  have eq : (o x).symm (x i) = (o y).symm (y i) := congrFun hr i
  rw [eo] at eq
  exact (o y).symm.injective eq

/-- Prefix reports agree exactly on the cylinder that fixes the
corresponding incidence sets in the original square names. -/
theorem reports_iff {o : Order m M} (ha : Adaptive o)
    (x y : Word m M) (H : ℕ) :
    (∀ k : Fin M, k.val < H → ∀ i, (x i = o x k ↔ y i = o y k)) ↔
    (∀ k : Fin M, k.val < H → ∀ i, (x i = o x k ↔ y i = o x k)) := by
  constructor
  · intro h k hk
    have he := ha x y k (fun j hj => h j (lt_trans hj hk))
    have h' := h k hk
    rw [← he] at h'
    exact h'
  · intro h k
    induction k using WellFoundedLT.induction with
    | ind k ih =>
      intro hk
      have he := ha x y k (fun j hj => ih j hj (lt_trans hj hk))
      rw [← he]
      exact h k hk

def residue (o : Order m M) (A : Finset (Fin M)) (x : Word m M) : ℕ :=
  (univ.filter fun i => ranks o x i ∉ A).card

/-- Unnormalized generating function. For the first H ranks take
A = {0,...,H-1}, then divide by M^m when M is positive. -/
theorem thinning {o : Order m M} (ha : Adaptive o)
    (A : Finset (Fin M)) (z : ℝ) :
    ∑ x : Word m M, z ^ residue o A x =
      ((A.card : ℝ) + ((M - A.card : ℕ) : ℝ) * z) ^ m := by
  let w : Fin M → ℝ := fun j => if j ∉ A then z else 1
  have total : ∑ j, w j = (A.card : ℝ) + ((M - A.card : ℕ) : ℝ) * z := by
    rw [← sum_add_sum_compl A]
    have h₁ : ∑ j ∈ A, w j = ∑ _j ∈ A, (1 : ℝ) :=
      sum_congr rfl fun j hj => by simp [w, hj]
    have h₂ : ∑ j ∈ Aᶜ, w j = ∑ _j ∈ Aᶜ, z :=
      sum_congr rfl fun j hj => by simp [w, mem_compl.mp hj]
    rw [h₁, h₂]
    simp [card_compl]
  calc
    _ = ∑ x : Word m M, ∏ i, w (x i) := by
      refine Fintype.sum_bijective (ranks o) (permutes ha) _ _ ?_
      intro x
      unfold residue
      rw [← prod_const, prod_filter]
    _ = ∏ _i : Fin m, ∑ j, w j :=
      (Fintype.prod_sum (fun (_ : Fin m) (j : Fin M) => w j)).symm
    _ = _ := by simp only [total, prod_const, card_univ, Fintype.card_fin]

#print axioms reports_iff
#print axioms thinning

end ProbeExposure
