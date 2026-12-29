import Observation

/-! Masked replacement under a parity prescription. For a fixed first
transcript, put in the mask only the positions to be replaced that
the transcript did not inspect. Test for that transcript and then for
a fresh one on the same hybrid word. -/
namespace Hybrid

open Finset
open scoped Classical
noncomputable section
variable {I J : Type} [DecidableEq I]

def mix (B : Finset I) (y x : I → Bool) (i : I) :=
  if i ∈ B then y i else x i

theorem unchanged (B : Finset I) (x y : I → Bool) (t : Observation.Tree I)
    (skip : ∀ i ∈ Observation.seen t x, i ∉ B) :
    Observation.run t x = Observation.run t (mix B y x) ∧
      Observation.seen t x = Observation.seen t (mix B y x) :=
  Observation.stable t _ _ fun i hi => by simp [mix, skip i hi]

variable [Fintype I]

theorem cylinder (B S : Finset I) (x y : I → Bool) :
    Observation.cylinder (mix B y) x S = Address.block x (S \ B) := by
  ext z
  rw [Observation.mem_cylinder, Observation.mem_cylinder]
  constructor
  · intro h i hi
    obtain ⟨hS,hn⟩ := mem_sdiff.mp hi
    simpa [mix,hn] using h i hS
  · intro h i hi
    by_cases hB : i ∈ B
    · simp [mix,hB]
    · have eq : x i = z i := h i (mem_sdiff.mpr ⟨hi,hB⟩)
      simp [mix,hB,eq]

variable [Fintype J]

/-- For fixed replacement bits, a short tree on a partially replaced
word gives the same event mass from an address law as from the cube. -/
theorem fixed (B : Finset I) (y : I → Bool) (R : J → Finset I) (v : J → Bool)
    (t : Observation.Tree I) (d : ℕ)
    (rank : ∀ S : Finset I, S.card ≤ d → Address.full R S)
    (short : ∀ x, Observation.run t x = true → (Observation.seen t x).card ≤ d) :
    (∑ x ∈ Observation.yes (mix B y) t, Address.weight R v x) =
      ∑ _x ∈ Observation.yes (mix B y) t, (1:ℝ) := by
  refine Observation.transport (mix B y) t _ _ (fun S => S.card ≤ d) ?_
    (fun x => short _)
  intro x S h
  rw [cylinder, Address.mass _ _ _ _ (rank _ ((card_le_card sdiff_subset).trans h))]
  simp

omit [Fintype I] in
def swap (B : Finset I) : ((I → Bool) × (I → Bool)) ≃ ((I → Bool) × (I → Bool)) where
  toFun p := (mix B p.2 p.1, mix B p.1 p.2)
  invFun p := (mix B p.2 p.1, mix B p.1 p.2)
  left_inv p := by
    apply Prod.ext <;> funext i <;> by_cases h : i ∈ B <;> simp [mix,h]
  right_inv p := by
    apply Prod.ext <;> funext i <;> by_cases h : i ∈ B <;> simp [mix,h]

theorem uniform (B : Finset I) (f : (I → Bool) → ℝ) :
    (∑ y, ∑ x, f (mix B y x)) = ∑ _y : I → Bool, ∑ x, f x := by
  have h := Equiv.sum_comp (swap B) (fun p => f p.1)
  change (∑ p : (I → Bool) × (I → Bool), f (mix B p.2 p.1)) =
      ∑ p : (I → Bool) × (I → Bool), f p.1 at h
  rw [Fintype.sum_prod_type, Fintype.sum_prod_type] at h
  exact (sum_comm.trans h).trans sum_comm

/-- Both expressions have the same normalizing denominator, the squared
size of the cube. The event represented by t may inspect both samples. -/
theorem joint (B : Finset I) (R : J → Finset I) (v : J → Bool)
    (t : Observation.Tree I) (d : ℕ)
    (rank : ∀ S : Finset I, S.card ≤ d → Address.full R S)
    (short : ∀ x, Observation.run t x = true → (Observation.seen t x).card ≤ d) :
    (∑ y, ∑ x ∈ Observation.yes (mix B y) t, Address.weight R v x) =
      ∑ _y : I → Bool, ∑ _x ∈ Observation.yes id t, (1:ℝ) := by
  simp_rw [fixed B _ R v t d rank short, Observation.yes, sum_filter]
  exact uniform B (fun x => if Observation.run t x = true then 1 else 0)

#print axioms unchanged
#print axioms cylinder
#print axioms fixed
#print axioms uniform
#print axioms joint
end
end Hybrid
