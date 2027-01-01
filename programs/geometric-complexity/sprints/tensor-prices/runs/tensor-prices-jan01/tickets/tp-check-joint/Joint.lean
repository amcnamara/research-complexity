import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.LinearAlgebra.BilinearMap
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
open Finset
namespace Joint
variable {E I : Type} [AddCommGroup E] [Module ℝ E]
abbrev Form (E : Type) [AddCommGroup E] [Module ℝ E] := E →ₗ[ℝ] ℝ

/-- Remove a constraint that is strict somewhere. No limiting feasible point
    or uniform positive gap is assumed. -/
theorem dropStrict (s : Finset I) (g : I → Form E) (f L : Form E)
    (valid : ∀ x, (∀ i ∈ s, 0 ≤ g i x) → 0 ≤ f x → 0 ≤ L x)
    (pos : ∃ x, (∀ i ∈ s, 0 ≤ g i x) ∧ 0 < f x) :
    ∃ t : ℝ, 0 ≤ t ∧ ∀ x, (∀ i ∈ s, 0 ≤ g i x) → 0 ≤ (L - t • f) x := by
  let A : Set ℝ := {a | ∃ y, (∀ i ∈ s, 0 ≤ g i y) ∧ 0 < f y ∧ a = L y / f y}
  obtain ⟨z,hz,pz⟩ := pos
  have ne : A.Nonempty := ⟨_, z, hz, pz, rfl⟩
  have lo : ∀ a ∈ A, 0 ≤ a := by
    rintro a ⟨x,hx,p,rfl⟩
    exact div_nonneg (valid x hx p.le) p.le
  refine ⟨sInf A, le_csInf ne lo, ?_⟩
  intro x hx
  simp only [LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul, sub_nonneg]
  rcases lt_trichotomy (f x) 0 with h|h|h
  · apply (div_le_iff_of_neg h).mp
    apply le_csInf ne
    rintro a ⟨y,hy,p,rfl⟩
    have q := valid (f y • x - f x • y) (by
      intro i hi
      rw [map_sub, map_smul, map_smul, smul_eq_mul, smul_eq_mul]
      exact sub_nonneg.mpr ((mul_nonpos_of_nonpos_of_nonneg h.le (hy i hi)).trans
        (mul_nonneg p.le (hx i hi)))) (by
      simp only [map_sub, map_smul, smul_eq_mul]
      exact le_of_eq (by ring))
    simp only [map_sub, map_smul, smul_eq_mul] at q
    rw [le_div_iff₀ p, div_mul_eq_mul_div, div_le_iff_of_neg h]
    linarith
  · rw [h,mul_zero]
    exact valid x hx h.ge
  · apply (le_div_iff₀ h).mp
    exact csInf_le ⟨0,lo⟩ ⟨x,hx,h,rfl⟩

variable [DecidableEq I]

/-- Homogeneous Farkas lemma on the subspace of free equations. -/
theorem farkas (s : Finset I) (g : I → Form E) (L : Form E)
    (valid : ∀ x, (∀ i ∈ s, 0 ≤ g i x) → 0 ≤ L x) :
    ∃ c : I → ℝ, (∀ i ∈ s, 0 ≤ c i) ∧ ∀ x, L x = ∑ i ∈ s, c i * g i x := by
  induction s using Finset.induction_on generalizing g L with
  | empty =>
    refine ⟨fun _ => 0, by simp, fun x => ?_⟩
    have h := valid (-x) (by simp)
    rw [map_neg] at h
    rw [sum_empty]
    exact le_antisymm (by linarith) (valid _ (by simp))
  | @insert i s hi ih =>
    have add (a : ℝ) (ha : 0 ≤ a) (b : I → ℝ) (hb : ∀ j ∈ s, 0 ≤ b j)
        (eq : ∀ x, L x = a * g i x + ∑ j ∈ s, b j * g j x) :
        ∃ c : I → ℝ, (∀ j ∈ insert i s, 0 ≤ c j) ∧
          ∀ x, L x = ∑ j ∈ insert i s, c j * g j x := by
      refine ⟨fun j => if j = i then a else b j, ?_, ?_⟩
      · intro j hj
        dsimp only
        split
        · exact ha
        · rename_i ne
          exact hb j ((mem_insert.mp hj).resolve_left ne)
      · intro x
        dsimp only
        rw [sum_insert hi, if_pos rfl, eq x]
        congr 1
        refine sum_congr rfl ?_
        intro j hj
        rw [if_neg (show j ≠ i from fun h => hi (h ▸ hj))]
    have ok (x : E) (hx : ∀ j ∈ s, 0 ≤ g j x) (p : 0 ≤ g i x) :=
      valid x (by simpa [forall_mem_insert] using And.intro p hx)
    by_cases pos : ∃ x, (∀ j ∈ s, 0 ≤ g j x) ∧ 0 < g i x
    · obtain ⟨a,ha,H⟩ := dropStrict s g (g i) L ok pos
      obtain ⟨b,hb,h⟩ := ih g (L - a • g i) H
      apply add a ha b hb
      intro x
      rw [← h]
      simp
    have neg : ∀ x, (∀ j ∈ s, 0 ≤ g j x) → 0 ≤ (-g i) x := by
      intro x hx
      simpa using le_of_not_gt (fun p => pos ⟨x,hx,p⟩ : ¬ 0 < g i x)
    by_cases zero : ∀ x, g i x = 0
    · obtain ⟨b,hb,h⟩ := ih g L (fun x hx => ok x hx (zero x).ge)
      exact add 0 le_rfl b hb (by simpa using h)
    push_neg at zero
    obtain ⟨w,hw⟩ := zero
    let v := (g i w)⁻¹ • w
    have hv : g i v = 1 := by simp [v,hw]
    let P : E →ₗ[ℝ] E := LinearMap.id - (g i).smulRight v
    have hp (x : E) : g i (P x) = 0 := by simp [P,hv]
    obtain ⟨b,hb,h⟩ := ih (fun j => (g j).comp P) (L.comp P)
      (fun x hx => ok (P x) hx (hp x).ge)
    let a := L v - ∑ j ∈ s, b j * g j v
    have eq (x : E) : L x = a * g i x + ∑ j ∈ s, b j * g j x := by
      have H := h x
      simp only [LinearMap.comp_apply, P, LinearMap.sub_apply, LinearMap.id_apply,
        LinearMap.smulRight_apply, map_sub, map_smul, smul_eq_mul, mul_sub,
        sum_sub_distrib] at H
      have dist : (∑ j ∈ s, b j * (g i x * g j v)) =
          g i x * ∑ j ∈ s, b j * g j v := by
        rw [mul_sum]
        exact sum_congr rfl (fun j _ => mul_left_comm _ _ _)
      rw [dist] at H
      unfold a
      linarith
    rcases le_total 0 a with ha|ha
    · exact add a ha b hb eq
    obtain ⟨c,hc,he⟩ := ih g (-g i) neg
    apply add 0 le_rfl (fun j => b j + (-a) * c j)
      (fun j hj => add_nonneg (hb j hj) (mul_nonneg (neg_nonneg.mpr ha) (hc j hj)))
    intro x
    rw [eq x, zero_mul, zero_add]
    simp only [add_mul, sum_add_distrib, mul_assoc, ← mul_sum, ← he, LinearMap.neg_apply]
    ring


/-- One scaling of the physical body pays every word and every vertex
    through the original slack labels. R may be an infinite row type.
    The finite sample only certifies validity, it adds no labels. -/
theorem joint {R C V : Type} [Fintype I] [Fintype C] [Fintype V]
    (g : I → Form E) (m t : C → Form E)
    (lift : R → E) (feas : ∀ y i, 0 ≤ g i (lift y))
    (v : V → E)
    (generate : ∀ x : E, (∀ i, 0 ≤ g i x) →
      ∃ p : V → ℝ, (∀ j, 0 ≤ p j) ∧ x = ∑ j, p j • v j)
    (deficit : ∀ j c, 0 ≤ t c (v j))
    (contact : ∀ j c, t c (v j) = 0 → 0 ≤ m c (v j)) :
    ∃ (D : ℝ) (row : R → I → ℝ) (col : C → I → ℝ),
      1 ≤ D ∧ (∀ y i, 0 ≤ row y i) ∧ (∀ c i, 0 ≤ col c i) ∧
      ∀ y c, m c (lift y) + D * t c (lift y) = ∑ i, row y i * col c i := by
  let b (j : V) (c : C) := |m c (v j)| / t c (v j)
  have nn (j c) : 0 ≤ b j c := div_nonneg (abs_nonneg _) (deficit _ _)
  let D := 1 + ∑ j, ∑ c, b j c
  have big : 1 ≤ D := le_add_of_nonneg_right
    (sum_nonneg fun j _ => sum_nonneg fun c _ => nn j c)
  let L (c : C) := m c + D • t c
  have test (j c) : 0 ≤ L c (v j) := by
    simp only [L, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul]
    rcases (deficit j c).eq_or_lt with h|h
    · simpa [← h] using contact j c h.symm
    have bd : b j c ≤ D := by
      calc
        _ ≤ ∑ a, b j a := single_le_sum (fun a _ => nn j a) (mem_univ c)
        _ ≤ ∑ u, ∑ a, b u a :=
          single_le_sum (fun u _ => sum_nonneg fun a _ => nn u a) (mem_univ j)
        _ ≤ D := le_add_of_nonneg_left zero_le_one
    have h' := (div_le_iff₀ h).mp bd
    linarith [neg_le_abs (m c (v j))]
  have valid (c : C) (x : E) (hx : ∀ i ∈ univ, 0 ≤ g i x) : 0 ≤ L c x := by
    obtain ⟨p,hp,eq⟩ := generate x (fun i => hx i (mem_univ _))
    rw [eq,map_sum]
    apply sum_nonneg
    intro j _
    rw [map_smul, smul_eq_mul]
    exact mul_nonneg (hp j) (test j c)
  choose col hcol eq using fun c => farkas univ g (L c) (valid c)
  refine ⟨D,fun y i => g i (lift y),col,big,feas,
    fun c i => hcol c i (mem_univ _),?_⟩
  intro y c
  change L c (lift y) = _
  rw [eq c]
  exact sum_congr rfl (fun i _ => mul_comm _ _)

#print axioms dropStrict
#print axioms farkas
#print axioms joint
end Joint
