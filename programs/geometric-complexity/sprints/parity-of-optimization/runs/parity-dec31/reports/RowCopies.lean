import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Pi
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- One shifted trial rules out a dimension in aggregate. No count of
   field elements is used. -/
namespace RowCopies
open Finset
variable {K V Z : Type} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup Z] [Module K Z] [FiniteDimensional K V]
variable {I A : Type} [Fintype I] [Fintype A]

/-- Combine the restrictions for all cyclic shifts of one trial.
    Their joint kernel on the still possible vectors is zero. -/
theorem shiftLoss (b : ℕ) (n : Fintype.card I = b+1)
    (f : I → V →ₗ[K] Z) (sep : ∀ v, (∀ i, f i v = 0) → v = 0) :
    (∑ i, Module.finrank K (LinearMap.ker (f i))) ≤ b * Module.finrank K V := by
  classical
  let test := LinearMap.pi (fun i => (f i).rangeRestrict)
  have inj : Function.Injective test := by
    intro x y eq
    have h : x - y = 0 := by
      apply sep
      intro i
      have q := congrArg Subtype.val (congrFun eq i)
      rw [map_sub, sub_eq_zero]
      exact q
    exact sub_eq_zero.mp h
  have rank := LinearMap.finrank_le_finrank_of_injective inj
  change Module.finrank K V ≤ Module.finrank K (∀ i, LinearMap.range (f i)) at rank
  rw [Module.finrank_pi_fintype] at rank
  have tot := sum_congr (s₁ := univ) rfl (fun i _ => (f i).finrank_range_add_finrank_ker)
  rw [sum_add_distrib, sum_const,card_univ,smul_eq_mul,n,add_mul,one_mul] at tot
  omega

/-- Average the trial over permutations of all assignments.
    No independence between the dimensions at different times is assumed. -/
theorem trial (b : ℕ) (n : Fintype.card I = b+1)
    (D E : A → ℕ) (move : I → Equiv.Perm A)
    (loss : ∀ a, (∑ i, E (move i a)) ≤ b * D a) :
    (b+1) * ∑ a, E a ≤ b * ∑ a, D a := by
  have h := sum_le_sum (s := univ) (fun a _ => loss a)
  rw [sum_comm, ← mul_sum] at h
  simp only [fun i => Equiv.sum_comp (move i) E, sum_const,card_univ,smul_eq_mul,n] at h
  exact h

theorem decay (b M : ℕ) (D : ℕ → A → ℕ)
    (start : ∀ a, D 0 a ≤ M)
    (loss : ∀ j, (b+1) * ∑ a, D (j+1) a ≤ b * ∑ a, D j a) (d : ℕ) :
    (b+1)^d * ∑ a, D d a ≤ b^d * (Fintype.card A * M) := by
  induction d with
  | zero =>
    simpa using (sum_le_sum (s := univ) (fun a _ => start a))
  | succ d ih =>
    calc
      _ = (b+1)^d * ((b+1) * ∑ a, D (d+1) a) := by rw [pow_succ,mul_assoc]
      _ ≤ (b+1)^d * (b * ∑ a, D d a) := Nat.mul_le_mul_left _ (loss d)
      _ = b * ((b+1)^d * ∑ a, D d a) := by ring
      _ ≤ b * (b^d * (Fintype.card A * M)) := Nat.mul_le_mul_left _ ih
      _ = _ := by rw [pow_succ]; ring

/-- A rotation through all symbols forces the anchor readings to be zero
    if the same fixed coordinate passes in all rotations. -/
theorem anchors {B R : Type} (zero : B) (v : R → B → K) (y : R → K)
    (per : R → Equiv.Perm B) (blank : ∀ i, v i zero = 0)
    (pass : ∀ s i, v i (per i s) = y i) : ∀ i s, v i s = 0 := by
  intro i s
  have h (a : B) : v i a = y i := by simpa using pass ((per i).symm a) i
  rw [h s, ← h zero, blank]

/-- Independence and one shared error of smaller rank force a
    nonzero combination in both the table and the listed sum. -/
theorem escape [FiniteDimensional K Z] (p r : V →ₗ[K] Z)
    (u : Submodule K Z) (w : Submodule K Z)
    (small : Module.finrank K (LinearMap.range r) < Module.finrank K V)
    (inj : Function.Injective (fun v => p v + r v))
    (inU : ∀ v, p v ∈ u) (inW : ∀ v, p v + r v ∈ w) :
    ∃ y : Z, y ≠ 0 ∧ y ∈ u ∧ y ∈ w := by
  have pos : 0 < Module.finrank K (LinearMap.ker r) := by
    have h := r.finrank_range_add_finrank_ker
    omega
  letI := Module.finrank_pos_iff.mp pos
  obtain ⟨a,ha⟩ := exists_ne (0 : LinearMap.ker r)
  have hz : r a.val = 0 := a.property
  refine ⟨p a.val, ?_, inU _, ?_⟩
  · intro h
    apply ha
    apply Subtype.ext
    change a.val = 0
    apply inj
    simp [hz,h]
  · simpa [hz] using inW a.val

#print axioms shiftLoss
#print axioms trial
#print axioms decay
#print axioms anchors
#print axioms escape
end RowCopies
