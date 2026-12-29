import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.LinearAlgebra.Dimension.Constructions

/- The quotient of the equation space by all available auxiliary columns is Y.
   V is the ambient prefix space at the cut. The varying hyperplane is
   the kernel of x composed with π. -/
namespace Reattachment
open LinearMap Module

variable {𝕜 V U Y : Type*} [Field 𝕜] [AddCommGroup V] [Module 𝕜 V]
  [AddCommGroup U] [Module 𝕜 U] [AddCommGroup Y] [Module 𝕜 Y]

def admitted (π : V →ₗ[𝕜] U) (q : V →ₗ[𝕜] Y) (x : U →ₗ[𝕜] 𝕜) :=
  ∀ y, ∃ v, x (π v) = 0 ∧ q v = y

/-- After quotienting, every name is attainable on the hyperplane iff the
    kernel on the unrestricted prefix space has a direction across it. -/
theorem admission (π : V →ₗ[𝕜] U) (q : V →ₗ[𝕜] Y) (x : U →ₗ[𝕜] 𝕜)
    (hπ : Function.Surjective π) (hq : Function.Surjective q) (hx : x ≠ 0) :
    admitted π q x ↔ ¬ (ker q).map π ≤ ker x := by
  constructor
  · intro h le
    apply hx
    ext u
    obtain ⟨v, rfl⟩ := hπ u
    obtain ⟨w, hw, he⟩ := h (q v)
    have hv : π (v - w) ∈ (ker q).map π :=
      ⟨v - w, mem_ker.mpr (by rw [map_sub, he, sub_self]), rfl⟩
    have hh := mem_ker.mp (le hv)
    simpa only [map_sub, hw, sub_zero, zero_apply] using hh
  · intro h y
    obtain ⟨v, rfl⟩ := hq y
    obtain ⟨u, hu, ne⟩ := SetLike.not_le_iff_exists.mp h
    obtain ⟨w, hw, rfl⟩ := hu
    have nz : x (π w) ≠ 0 := fun he => ne (mem_ker.mpr he)
    refine ⟨v - (x (π v) / x (π w)) • w, ?_, ?_⟩
    · rw [map_sub, map_smul, map_sub, map_smul, smul_eq_mul,
        div_mul_cancel₀ _ nz, sub_self]
    · rw [map_sub, map_smul, mem_ker.mp hw, smul_zero, sub_zero]

variable {ι : Type*} [FiniteDimensional 𝕜 U]

theorem smallSpan (L : ι → Submodule 𝕜 U) (pool : Finset ι) :
    ∃ D : Submodule 𝕜 U, (∀ j ∈ pool, L j ≤ D) ∧
      finrank 𝕜 D ≤ ∑ j ∈ pool, finrank 𝕜 (L j) := by
  classical
  induction pool using Finset.induction_on with
  | empty => exact ⟨⊥, by simp, by simp⟩
  | @insert j pool hn ih =>
    obtain ⟨D, hd, hsize⟩ := ih
    refine ⟨L j ⊔ D, ?_, ?_⟩
    · intro i hi
      rcases Finset.mem_insert.mp hi with rfl | hi
      · exact le_sup_left
      · exact le_trans (hd i hi) le_sup_right
    · rw [Finset.sum_insert hn]
      have h := (L j).finrank_sup_add_finrank_inf_eq D
      omega

/-- One normal frustrates the entire menu. Each member may have a different
    cut, ambient prefix space, quotient and projection onto the same U. -/
theorem oneNormal {X Z : ι → Type*}
    [∀ i, AddCommGroup (X i)] [∀ i, Module 𝕜 (X i)]
    [∀ i, AddCommGroup (Z i)] [∀ i, Module 𝕜 (Z i)]
    [∀ i, FiniteDimensional 𝕜 (X i)]
    (π : ∀ i, X i →ₗ[𝕜] U) (q : ∀ i, X i →ₗ[𝕜] Z i)
    (hπ : ∀ i, Function.Surjective (π i)) (hq : ∀ i, Function.Surjective (q i))
    (pool : Finset ι)
    (cost : (∑ i ∈ pool, (finrank 𝕜 (X i) - finrank 𝕜 (Z i))) < finrank 𝕜 U) :
    ∃ x : U →ₗ[𝕜] 𝕜, x ≠ 0 ∧ ∀ i ∈ pool, ¬admitted (π i) (q i) x := by
  obtain ⟨D, hD, price⟩ := smallSpan (fun i => (ker (q i)).map (π i)) pool
  have lt : finrank 𝕜 D < finrank 𝕜 U := by
    refine lt_of_le_of_lt (price.trans (Finset.sum_le_sum ?_)) cost
    intro i _
    have h := (q i).finrank_range_add_finrank_ker
    rw [range_eq_top.mpr (hq i), finrank_top] at h
    exact (Submodule.finrank_map_le (π i) (ker (q i))).trans (by omega)
  have proper : D < ⊤ := lt_top_iff_ne_top.mpr (fun e => by
    rw [e, finrank_top] at lt
    exact (lt_irrefl _ lt))
  obtain ⟨x, hx, sub⟩ := D.exists_le_ker_of_lt_top proper
  exact ⟨x, hx, fun i hi a =>
    (admission _ _ x (hπ i) (hq i) hx).mp a ((hD i hi).trans sub)⟩

omit [FiniteDimensional 𝕜 U] in
/-- Exactness on a single codeword and the local identities force the
    reported record to be outside the legal graph. -/
theorem wrongWord {I H B : Type*} (A : V →ₗ[𝕜] U)
    (β : U) (nz : β ≠ 0) (u : I → V) (read : I → V × U → H)
    (send : I → H → B) (decode : (I → B) → V × U)
    (exactCode : ∀ z, decode (fun j => send j (read j z)) = z)
    (agree : ∀ j, read j (u j, A (u j)) = read j (0, β)) :
    ¬ ∃ v, decode (fun j => send j (read j (u j, A (u j)))) = (v, A v) := by
  rintro ⟨v, hv⟩
  have he : (fun j => send j (read j (u j, A (u j)))) =
      (fun j => send j (read j (0, β))) := funext (fun j => congrArg (send j) (agree j))
  rw [he, exactCode] at hv
  obtain ⟨h0, hβ⟩ := Prod.mk.inj hv
  exact nz (hβ.trans (by rw [← h0, map_zero]))

#print axioms admission
#print axioms smallSpan
#print axioms oneNormal
#print axioms wrongWord
end Reattachment
