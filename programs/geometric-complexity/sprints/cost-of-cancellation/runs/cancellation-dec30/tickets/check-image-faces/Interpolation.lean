import Mathlib.Data.Sym.Card
import Mathlib.RingTheory.Finiteness.Basic
import Mathlib.LinearAlgebra.Dimension.DivisionRing
import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- Vertex counting by evaluation. Rows are real functions on the whole vertex set.
   The extra generator in b is the constant one. No upper bound theorem is assumed. -/
open Finset Submodule Module
namespace ImageFaces
noncomputable section
variable {I J : Type} {n q : ℕ}

def monomial (b : Fin (n+1) → I → ℝ) (s : Sym (Fin (n+1)) q) : I → ℝ :=
  ((s : Multiset (Fin (n+1))).map b).prod

def polys (b : Fin (n+1) → I → ℝ) (q : ℕ) : Submodule ℝ (I → ℝ) :=
  span ℝ (Set.range (monomial (q := q) b))

private theorem mul_mem {b : Fin (n+1) → I → ℝ} {x y : I → ℝ}
    (hx : x ∈ span ℝ (Set.range b)) (hy : y ∈ polys b q) :
    x * y ∈ polys b (q+1) := by
  induction hx using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨i, rfl⟩ := hx
    unfold polys at hy
    induction hy using Submodule.span_induction with
    | mem y hy =>
      obtain ⟨s, rfl⟩ := hy
      apply subset_span
      exact ⟨Sym.cons i s, by simp [monomial, Sym.coe_cons]⟩
    | zero => rw [mul_zero]; exact zero_mem _
    | add _ _ _ _ h₁ h₂ => rw [mul_add]; exact add_mem h₁ h₂
    | smul a _ _ ih => rw [mul_smul_comm]; exact Submodule.smul_mem _ a ih
  | zero => rw [zero_mul]; exact zero_mem _
  | add _ _ _ _ h₁ h₂ => rw [add_mul]; exact add_mem h₁ h₂
  | smul a _ _ ih => rw [smul_mul_assoc]; exact Submodule.smul_mem _ a ih

private theorem product_mem {b : Fin (n+1) → I → ℝ} (one : 1 ∈ span ℝ (Set.range b))
    {z : J → I → ℝ} (hz : ∀ j, z j ∈ span ℝ (Set.range b))
    (S : Finset J) (bound : S.card ≤ q) : ∏ j ∈ S, z j ∈ polys b q := by
  classical
  have exact_degree : ∏ j ∈ S, z j ∈ polys b S.card := by
    clear bound
    induction S using Finset.induction_on with
    | empty =>
      rw [prod_empty, card_empty]
      apply subset_span
      exact ⟨Sym.nil, by simp [monomial]⟩
    | insert j s hj ih =>
      rw [prod_insert hj, card_insert_of_not_mem hj]
      exact mul_mem (hz j) ih
  induction q, bound using Nat.le_induction with
  | base => exact exact_degree
  | succ q _ ih => simpa only [one_mul] using mul_mem one ih

private theorem triangular {A : Type} [Fintype A] (p : A → I → ℝ) (atPoint : A → I)
    (u : A → ℝ) (inj : Function.Injective u) (diag : ∀ i, p i (atPoint i) ≠ 0)
    (vanish : ∀ i j, u i < u j → p i (atPoint j) = 0) :
    LinearIndependent ℝ p := by
  classical
  refine Fintype.linearIndependent_iff.mpr fun c hc i => ?_
  by_contra hi
  let S := univ.filter fun a => c a ≠ 0
  obtain ⟨v, hv, hmax⟩ := exists_max_image S u ⟨i, mem_filter.mpr ⟨mem_univ _, hi⟩⟩
  have he := congrFun hc (atPoint v)
  rw [sum_apply, sum_eq_single v] at he
  · exact mul_ne_zero (mem_filter.mp hv).2 (diag v) he
  · intro w _ hw
    by_cases h : c w = 0
    · simp [h]
    have hlt := lt_of_le_of_ne (hmax w (mem_filter.mpr ⟨mem_univ _, h⟩)) (inj.ne hw)
    simp [vanish w v hlt]
  · simp

theorem eval_bound {b : Fin (n+1) → I → ℝ} (one : 1 ∈ span ℝ (Set.range b))
    {z : J → I → ℝ} (hz : ∀ j, z j ∈ span ℝ (Set.range b))
    (u : I → ℝ) (inj : Function.Injective u)
    (S : I → Finset J) (A : Finset I) (deg : ∀ i ∈ A, (S i).card ≤ q)
    (nz : ∀ i, ∀ j ∈ S i, z j i ≠ 0)
    (drop : ∀ v w, u v < u w → ∃ j ∈ S v, z j w = 0) :
    A.card ≤ (n+q).choose q := by
  classical
  let p : A → I → ℝ := fun v => ∏ j ∈ S v.val, z j
  have li : LinearIndependent ℝ p := by
    apply triangular p Subtype.val (u ∘ Subtype.val) (inj.comp Subtype.val_injective)
    · intro v
      dsimp [p]
      rw [prod_apply]
      exact prod_ne_zero_iff.mpr (nz v.val)
    · intro v w h
      obtain ⟨j, hj, hjw⟩ := drop v.val w.val h
      dsimp [p]
      rw [prod_apply]
      exact prod_eq_zero hj hjw
  have hs : span ℝ (Set.range p) ≤ polys b q := by
    apply span_le.mpr
    rintro _ ⟨v, rfl⟩
    exact product_mem one hz _ (deg v.val v.property)
  calc
    _ = Fintype.card A := (Fintype.card_coe _).symm
    _ = finrank ℝ (span ℝ (Set.range p)) := (finrank_span_eq_card li).symm
    _ ≤ finrank ℝ (polys b q) := by
      letI : Module.Finite ℝ (polys b q) :=
        Module.Finite.span_of_finite ℝ (Set.finite_range (monomial (q := q) b))
      exact Submodule.finrank_mono hs
    _ ≤ Fintype.card (Sym (Fin (n+1)) q) := finrank_range_le_card (monomial b)
    _ = _ := by rw [Sym.card_sym_eq_choose, Fintype.card_fin, show n+1+q-1=n+q by omega]

def minus [Fintype J] (z : J → I → ℝ) (v : I) : Finset J :=
  univ.filter fun j => z j v < 0

private theorem half [Fintype J] {b : Fin (n+1) → I → ℝ}
    (one : 1 ∈ span ℝ (Set.range b)) {z : J → I → ℝ}
    (hz : ∀ j, z j ∈ span ℝ (Set.range b))
    (u : I → ℝ) (inj : Function.Injective u) {sl : J → I → ℝ}
    (nonneg : ∀ j v, 0 ≤ sl j v) (supp : ∀ j v, sl j v ≠ 0 → z j v = 0)
    (gap : ∀ v w, u v - u w = ∑ j, z j v * sl j w)
    (A : Finset I) (h : ∀ i ∈ A, (minus z i).card ≤ q) :
    A.card ≤ (n+q).choose q := by
  apply eval_bound one hz u inj (minus z) A h
  · exact fun _ _ hj => (mem_filter.mp hj).2.ne
  intro v w hvw
  by_contra! bad
  have aux : 0 ≤ u v - u w := by
    rw [gap]
    refine sum_nonneg fun j _ => ?_
    by_cases ht : z j v < 0
    · have h₀ : sl j w = 0 := by
        by_contra hu
        exact bad j (mem_filter.mpr ⟨mem_univ _, ht⟩) (supp j w hu)
      simp [h₀]
    · exact mul_nonneg (not_lt.mp ht) (nonneg j w)
  exact (not_le.mpr hvw) (sub_nonneg.mp aux)

/-- m rows in dimension t. The z are the objective coefficients supported on
    active facets, sl are the slacks. Their evaluations need only lie in the
    span of m-t+1 functions including the constant. -/
theorem vertices {m t : ℕ} [Fintype I] (ht : t ≤ m)
    {b : Fin (m-t+1) → I → ℝ} (one : 1 ∈ span ℝ (Set.range b))
    {z : Fin m → I → ℝ} (hz : ∀ j, z j ∈ span ℝ (Set.range b))
    (u : I → ℝ) (inj : Function.Injective u) {sl : Fin m → I → ℝ}
    (nonneg : ∀ j v, 0 ≤ sl j v) (supp : ∀ j v, sl j v ≠ 0 → z j v = 0)
    (gap : ∀ v w, u v - u w = ∑ j, z j v * sl j w)
    (size : ∀ v, (minus z v).card + (minus (-z) v).card ≤ t) :
    Fintype.card I ≤ (m-(t+1)/2).choose (m-t) + (m-(t+2)/2).choose (m-t) := by
  classical
  let P := fun v => (minus z v).card ≤ t/2
  have h₁ := half one hz u inj nonneg supp gap (univ.filter P) (q := t/2)
    (fun _ h => (mem_filter.mp h).2)
  have rev : Function.Injective (-u) := fun i j h => inj (neg_injective h)
  have h₂ := half one (z := -z) (fun j => Submodule.neg_mem _ (hz j)) (-u) rev nonneg
    (fun j v h => by simp [supp j v h])
    (fun v w => by simp only [Pi.neg_apply, neg_mul, sum_neg_distrib, ← gap]; ring)
    (univ.filter fun v => ¬ P v) (q := (t-1)/2) (by
      intro v hv
      have hn : ¬ (minus z v).card ≤ t/2 := (mem_filter.mp hv).2
      have ht' := size v
      omega)
  rw [Nat.choose_symm_of_eq_add (show m-t+t/2 = t/2+(m-t) by omega),
    show m-t+t/2 = m-(t+1)/2 by omega] at h₁
  have ht0 : 0 < t ∨ t = 0 := by omega
  rcases ht0 with ht0 | ht0
  · rw [Nat.choose_symm_of_eq_add (show m-t+(t-1)/2 = (t-1)/2+(m-t) by omega),
      show m-t+(t-1)/2 = m-(t+2)/2 by omega] at h₂
    have HH := Nat.add_le_add h₁ h₂
    rw [filter_card_add_filter_neg_card_eq_card P, card_univ] at HH
    exact HH
  · have he : univ.filter P = univ := by
      apply filter_true_of_mem
      intro v _
      unfold P
      have := size v
      omega
    rw [he, card_univ] at h₁
    exact h₁.trans (Nat.le_add_right _ _)

#print axioms vertices

#print axioms eval_bound

end
end ImageFaces
