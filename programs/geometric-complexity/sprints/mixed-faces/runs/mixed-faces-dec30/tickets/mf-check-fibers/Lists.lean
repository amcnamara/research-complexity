import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Quotient.Basic
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Ring
open Module Submodule LinearMap Finset

noncomputable section
namespace WinnerCheck
abbrev Vec (m : ℕ) := Fin m → ℝ
abbrev Mat (m : ℕ) := Fin m → Vec m
variable {m : ℕ}

/-- A translated cube intersects a linear space in at most two choices
    per independent restricted coordinate. -/
theorem pivot (S : Finset (Vec m)) (lo hi : Vec m)
    (binary : ∀ u ∈ S, ∀ i, u i = lo i ∨ u i = hi i) :
    S.card ≤ 2 ^ finrank ℝ (span ℝ (S : Set (Vec m))) := by
  classical
  let P := span ℝ (S : Set (Vec m))
  let c : Fin m → Dual ℝ P := fun j => (LinearMap.proj j).comp P.subtype
  obtain ⟨B, sub, eq, ind⟩ := exists_linearIndependent ℝ (Set.range c)
  letI : Finite B := ind.finite
  letI := Fintype.ofFinite B
  have size : Fintype.card B ≤ finrank ℝ P :=
    ind.fintype_card_le_finrank.trans_eq Subspace.dual_finrank_eq
  choose j hj using (fun f : B => sub f.prop)
  let code : S → B → Bool := fun u f => decide (u.val (j f) = lo (j f))
  have inj : Function.Injective code := by
    intro x y h
    let X : P := ⟨x.val, subset_span x.prop⟩
    let Y : P := ⟨y.val, subset_span y.prop⟩
    have agree (f : Dual ℝ P) (hf : f ∈ span ℝ B) : f X = f Y := by
      induction hf using Submodule.span_induction with
      | mem f hf =>
        let b : B := ⟨f, hf⟩
        have e := congrFun h b
        simp only [code, decide_eq_decide] at e
        rw [← show c (j b) = f from hj b]
        change x.val (j b) = y.val (j b)
        rcases binary _ x.prop (j b) with a | a
        · exact a.trans (e.mp a).symm
        rcases binary _ y.prop (j b) with d | d
        · exact (e.mpr d).trans d.symm
        exact a.trans d.symm
      | zero => rfl
      | add f g _ _ ef eg => simp [ef, eg]
      | smul r f _ ef => simp [ef]
    apply Subtype.ext
    funext i
    exact agree (c i) (by rw [eq]; exact subset_span (Set.mem_range_self i))
  have h := Fintype.card_le_of_injective code inj
  rw [Fintype.card_fun, Fintype.card_bool, Fintype.card_coe] at h
  exact h.trans (Nat.pow_le_pow_right (by decide) size)

/-- The j-th column is v j times u. -/
def outer (u : Vec m) : Vec m →ₗ[ℝ] Mat m :=
  LinearMap.pi fun j => (LinearMap.proj j).smulRight u

/-- For independent fixed words, the dimensions of the kernels modulo H
    add inside H. No randomness assumption on H is used. -/
theorem total {I : Type} [Fintype I] (H : Submodule ℝ (Mat m))
    (u : I → Vec m) (ind : LinearIndependent ℝ u) :
    ∑ i, finrank ℝ (ker (H.mkQ.comp (outer (u i)))) ≤ finrank ℝ H := by
  let K := fun i => ker (H.mkQ.comp (outer (u i)))
  let L : ((i : I) → K i) →ₗ[ℝ] Mat m :=
    ∑ i, (outer (u i)).comp ((K i).subtype.comp (LinearMap.proj i))
  have app (v : (i : I) → K i) : L v = ∑ i, outer (u i) (v i) :=
    LinearMap.sum_apply _ _ _
  have mem (v : (i : I) → K i) : L v ∈ H := by
    rw [app]
    exact H.sum_mem fun i _ => (Submodule.Quotient.mk_eq_zero H).mp (v i).prop
  have inj : Function.Injective L := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro v hv
    rw [app] at hv
    funext i
    apply Subtype.ext
    funext j
    have h := congrFun hv j
    rw [Finset.sum_apply] at h
    exact Fintype.linearIndependent_iff.mp ind (fun k => (v k).val j) h i
  have h := LinearMap.finrank_le_finrank_of_injective
    (f := L.codRestrict H mem) (fun _ _ e => inj (congrArg Subtype.val e))
  rw [Module.finrank_pi_fintype] at h
  exact h

/-- Count all the fixed vectors of a translated binary cube whose outer
    product loses more than half the free rank modulo a small space. -/
theorem badList (hm : 0 < m) (H : Submodule ℝ (Mat m))
    (dim : 16 * finrank ℝ H ≤ m*m) (S : Finset (Vec m)) (lo hi : Vec m)
    (binary : ∀ u ∈ S, ∀ i, u i = lo i ∨ u i = hi i)
    (bad : ∀ u ∈ S, 2 * finrank ℝ (LinearMap.range (H.mkQ.comp (outer u))) < m) :
    S.card ≤ 2 ^ (m/8) := by
  classical
  obtain ⟨B, sub, eq, ind⟩ := exists_linearIndependent ℝ (S : Set (Vec m))
  letI : Finite B := ind.finite
  letI := Fintype.ofFinite B
  have lower (b : B) : m ≤ 2 * finrank ℝ (ker (H.mkQ.comp (outer b.val))) := by
    have h := (H.mkQ.comp (outer b.val)).finrank_range_add_finrank_ker
    rw [show finrank ℝ (Vec m) = m by
          exact (Module.finrank_pi ℝ (ι := Fin m)).trans (Fintype.card_fin _)] at h
    have ht := bad _ (sub b.prop)
    omega
  have h := Finset.sum_le_sum (s := Finset.univ) (fun b _ => lower b)
  rw [Finset.sum_const_nat (m := m) (fun _ _ => rfl), Finset.card_univ, ← Finset.mul_sum] at h
  have t := h.trans (Nat.mul_le_mul_left 2 (total H _ ind))
  have small : 8 * Fintype.card B ≤ m := by
    apply Nat.le_of_mul_le_mul_right _ hm
    rw [mul_assoc]
    omega
  refine (pivot S lo hi binary).trans (Nat.pow_le_pow_right (by decide) ?_)
  have count := finrank_span_eq_card ind
  rw [Subtype.range_val, eq] at count
  rw [count]
  change Fintype.card B ≤ m/8
  omega

#print axioms badList
end WinnerCheck
