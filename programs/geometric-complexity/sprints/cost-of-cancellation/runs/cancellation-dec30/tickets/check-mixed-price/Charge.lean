import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace MixedPrice
open Module Finset
open scoped Classical

section
variable {V A I G B : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
    [Fintype A] [Fintype G] [Fintype B]

/-- A row of the product restricted to a set of physical gates. -/
noncomputable def row (Z : A → I → G → ℝ) (S : G → V)
    (H : Finset G) (a : A) (i : I) : V := ∑ g ∈ H, Z a i g • S g

/-- Count one incidence per mode, including only nonzero outer products. -/
noncomputable def degree (Z : A → I → G → ℝ) (S : G → V) (g : G) : ℕ :=
  #{a | ∃ i, Z a i g • S g ≠ 0}

/-- E may even be smaller than the span of the mode rows. U need only
contain the aggregate responses on H, even if individual terms cancel. -/
theorem charge (Z : A → I → G → ℝ) (S : G → V) (H : Finset G)
    (b : A → B) (E : B → Submodule ℝ V) (U : Submodule ℝ V) (T : ℕ)
    (size : ∀ s, finrank ℝ (E s) = T)
    (coverE : ∀ a, E (b a) ≤ Submodule.span ℝ (Set.range (row Z S univ a)))
    (coverU : ∀ a i, row Z S H a i ∈ U) :
    ∑ s, #{a | b a = s} * (T - finrank ℝ ↥(U ⊓ E s)) ≤
      ∑ g ∈ univ \ H, degree Z S g := by
  let P (a : A) (g : G) := ∃ i, Z a i g • S g ≠ 0
  let L (a : A) := (univ \ H).filter (P a)
  let r (s : B) := T - finrank ℝ ↥(U ⊓ E s)
  have perMode (a : A) : r (b a) ≤ (L a).card := by
    let gen : ↥(L a) → V := fun g => S g.val
    let W := Submodule.span ℝ (Set.range gen)
    have inc : E (b a) ≤ U ⊔ W := by
      refine (coverE a).trans (Submodule.span_le.mpr ?_)
      rintro _ ⟨i, rfl⟩
      change (∑ g, Z a i g • S g) ∈ U ⊔ W
      rw [← sum_sdiff (subset_univ H)]
      apply Submodule.add_mem
      · apply (show W ≤ U ⊔ W from le_sup_right)
        apply W.sum_mem
        intro g hg
        by_cases h : Z a i g • S g = 0
        · exact h.symm ▸ W.zero_mem
        · have hg' : g ∈ L a := mem_filter.mpr ⟨hg, i, h⟩
          exact W.smul_mem _ (Submodule.subset_span (Set.mem_range.mpr ⟨⟨g, hg'⟩, rfl⟩))
      · exact (show U ≤ U ⊔ W from le_sup_left) (coverU a i)
    have h1 := Submodule.finrank_mono (sup_le (show U ≤ U ⊔ W from le_sup_left) inc)
    have h2 := Submodule.finrank_sup_add_finrank_inf_eq U W
    have h3 := Submodule.finrank_sup_add_finrank_inf_eq U (E (b a))
    rw [size] at h3
    have h4 : finrank ℝ W ≤ (L a).card := by
      simpa only [Fintype.card_coe] using (finrank_range_le_card (R := ℝ) gen)
    unfold r
    omega
  calc
    _ = ∑ a, r (b a) := by
      rw [← sum_fiberwise univ b (fun a => r (b a))]
      apply sum_congr rfl
      intro s _
      rw [← smul_eq_mul, ← sum_const]
      exact sum_congr rfl fun a ha => by rw [(mem_filter.mp ha).2]
    _ ≤ ∑ a, (L a).card := sum_le_sum fun a _ => perMode a
    _ = _ := by
      simp only [L, degree, P, card_filter]
      exact sum_comm
end

/-- Quantitative loss bound. x i counts missing directions in block i+2.
The extra linear term makes this exact when an initial interval is full. -/
theorem prefix_bound (T : ℕ) (x : ℕ → ℕ) (q : ℕ) (cap : ∀ i < q, x i ≤ T) :
    (∑ i ∈ range q, x i) * ((∑ i ∈ range q, x i) + T) ≤
      2 * T * ∑ i ∈ range q, (i+1) * x i := by
  induction q with
  | zero => simp
  | succ q ih =>
    have prev (i : ℕ) (hi : i < q) := cap i (Nat.lt_succ_of_lt hi)
    have h := ih prev
    let D := ∑ i ∈ range q, x i
    have le : D ≤ q*T := by
      calc
        D ≤ ∑ _i ∈ range q, T := sum_le_sum fun i hi => prev i (mem_range.mp hi)
        _ = q*T := by simp
    have diff : 2*D + x q + T ≤ 2*T*(q+1) := by
      calc
        _ ≤ 2*(q*T) + T + T :=
          Nat.add_le_add_right (Nat.add_le_add (Nat.mul_le_mul_left _ le)
            (cap q (Nat.lt_succ_self q))) _
        _ = _ := by ring
    rw [sum_range_succ, sum_range_succ, mul_add (2*T)]
    calc
      _ = D*(D+T) + (2*D+x q+T)*x q := by dsimp [D]; ring
      _ ≤ _ := by
        rw [← mul_assoc (2*T) (q+1)]
        exact Nat.add_le_add h (Nat.mul_le_mul_right _ diff)

theorem weighted_budget (T m q budget : ℕ) (x : ℕ → ℕ)
    (cap : ∀ i < q, x i ≤ T)
    (cost : ∑ i ∈ range q, ((i+1)*m)*x i ≤ budget) :
    m * ((∑ i ∈ range q, x i) * ((∑ i ∈ range q, x i) + T)) ≤ 2*T*budget := by
  apply (Nat.mul_le_mul_left m (prefix_bound T x q cap)).trans
  rw [mul_left_comm m, Finset.mul_sum]
  apply Nat.mul_le_mul_left
  exact le_trans (le_of_eq (sum_congr rfl fun _ _ => by ring)) cost

#print axioms charge
#print axioms prefix_bound
#print axioms weighted_budget

end MixedPrice
