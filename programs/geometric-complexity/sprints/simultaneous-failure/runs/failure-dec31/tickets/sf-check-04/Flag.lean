import Mathlib.Data.Matrix.Rank
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
open Module Finset

/-!
At one fixed vertex the residual columns remaining along a flag span a
decreasing sequence. Project each span to the rows becoming tight now.
Projection is implemented by keeping all row indices and zeroing the rest.
The following statements use zero-based steps, so I (h+1) follows I h.
-/

namespace ResidualCheck
noncomputable section

variable {B C : Type*}
open scoped Classical

def keep (J : Finset B) : (B → ℝ) →ₗ[ℝ] (B → ℝ) where
  toFun z i := if i ∈ J then z i else 0
  map_add' x y := by ext i; by_cases hi : i ∈ J <;> simp [hi]
  map_smul' a x := by ext i; by_cases hi : i ∈ J <;> simp [hi]

def cols (H : Matrix B C ℝ) (I : Finset C) :=
  Submodule.span ℝ (H.col '' (I : Set C))

def loss (H : Matrix B C ℝ) (J : Finset B) (I : Finset C) : ℕ :=
  finrank ℝ ((cols H I).map (keep J))

variable [Fintype B]

private theorem drop (H : Matrix B C ℝ) (J : Finset B) {I K : Finset C}
    (hs : K ⊆ I) (hz : ∀ i ∈ J, ∀ c ∈ K, H i c = 0) :
    loss H J I + finrank ℝ (cols H K) ≤ finrank ℝ (cols H I) := by
  have h₁ : cols H K ≤ cols H I :=
    Submodule.span_mono (Set.image_mono (show (K : Set C) ⊆ I from hs))
  have h₂ : cols H K ≤ LinearMap.ker (keep J) := by
    apply Submodule.span_le.mpr
    rintro _ ⟨c, hc, rfl⟩
    apply LinearMap.mem_ker.mpr
    ext i
    by_cases hi : i ∈ J
    · simp [keep, hi, hz i hi c hc]
    · simp [keep, hi]
  have h := ((keep J).domRestrict (cols H I)).finrank_range_add_finrank_ker
  rw [LinearMap.range_domRestrict, LinearMap.ker_domRestrict,
      ← Submodule.finrank_map_subtype_eq, Submodule.map_comap_eq,
      Submodule.range_subtype] at h
  exact (Nat.add_le_add_left (Submodule.finrank_mono (le_inf h₁ h₂)) _).trans h.le

/-- Charge all steps to a single ordinary matrix rank. There is no
assumption on different matrices at other vertices or other flags. -/
theorem flag_rank [Fintype C] (H : Matrix B C ℝ) (J : ℕ → Finset B)
    (I : ℕ → Finset C) (t : ℕ)
    (hs : ∀ h < t, I (h+1) ⊆ I h)
    (hz : ∀ h < t, ∀ i ∈ J h, ∀ c ∈ I (h+1), H i c = 0) :
    ∑ h ∈ range t, loss H (J h) (I h) ≤ H.rank := by
  have aux (u : ℕ) (hu : u ≤ t) :
      (∑ h ∈ range u, loss H (J h) (I h)) + finrank ℝ (cols H (I u)) ≤ H.rank := by
    induction u with
    | zero =>
      rw [sum_range_zero, zero_add, Matrix.rank_eq_finrank_span_cols]
      apply Submodule.finrank_mono
      apply Submodule.span_mono
      rintro _ ⟨c, _, rfl⟩
      exact ⟨c, rfl⟩
    | succ u ih =>
      have h := drop H (J u) (hs u hu) (hz u hu)
      rw [sum_range_succ, add_assoc]
      exact (Nat.add_le_add_left h _).trans (ih (by omega))
  exact (Nat.le_add_right _ _).trans (aux t le_rfl)

/-- The support of a block of opposite payload probes on the new rows. -/
def active (G : Matrix B C ℝ) (J : Finset B) {m : ℕ} (c : Fin m → C) : Finset B :=
  J.filter (fun i => ∃ k, G i (c k) ≠ 0)

def extendByZero (S : Finset B) : (↥S → ℝ) →ₗ[ℝ] (B → ℝ) where
  toFun z i := if hi : i ∈ S then z ⟨i, hi⟩ else 0
  map_add' x y := by ext i; by_cases hi : i ∈ S <;> simp [hi]
  map_smul' a x := by ext i; by_cases hi : i ∈ S <;> simp [hi]

omit [Fintype B] in
private theorem supported (G : Matrix B C ℝ) (J : Finset B) {m : ℕ}
    (c : Fin m → C) (k : Fin m) :
    keep J (G.col (c k)) ∈ LinearMap.range (extendByZero (active G J c)) := by
  refine ⟨fun i => G i.val (c k), ?_⟩
  ext i
  by_cases hi : i ∈ J
  · by_cases he : ∃ u, G i (c u) ≠ 0
    · simp [keep, extendByZero, active, hi, he]
    · have h0 : G i (c k) = 0 := by_contra fun hn => he ⟨k, hn⟩
      simp [keep, extendByZero, active, hi, he, h0]
  · simp [keep, extendByZero, active, hi]

/-- The signed block of the original columns reads the coordinate basis.
The number of active rows in the surrogate plus the same loss controls m. -/
theorem probe (G H : Matrix B C ℝ) (J : Finset B) (I : Finset C) {m : ℕ}
    (c : Fin m → C) (hc : ∀ k, c k ∈ I)
    (A : (B → ℝ) →ₗ[ℝ] (Fin m → ℝ))
    (read : ∀ k, A (keep J ((G+H).col (c k))) = Pi.single k 1) :
    m ≤ loss H J I + (active G J c).card := by
  let U := (cols H I).map (keep J)
  let W := LinearMap.range (extendByZero (active G J c))
  have htop : (U ⊔ W).map A = ⊤ := by
    have basis (k : Fin m) : Pi.single k (1 : ℝ) ∈ (U ⊔ W).map A := by
      have hu : keep J (H.col (c k)) ∈ U :=
        Submodule.mem_map.mpr ⟨_, Submodule.subset_span ⟨c k, hc k, rfl⟩, rfl⟩
      have hw : keep J (G.col (c k)) ∈ W := supported G J c k
      refine Submodule.mem_map.mpr ⟨_, Submodule.add_mem_sup hu hw, ?_⟩
      rw [← read k, ← map_add]
      have col : H.col (c k) + G.col (c k) = (G+H).col (c k) := by
        ext i
        simp [add_comm]
      rw [col]
    refine top_unique (fun z _ => ?_)
    have eq : z = ∑ i, z i • (Pi.single i 1 : Fin m → ℝ) := by
      ext i
      simp [sum_apply, Pi.single_apply]
    rw [eq]
    exact Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (basis i)
  have hp : m ≤ finrank ℝ (U ⊔ W : Submodule ℝ (B → ℝ)) := by
    have h := Submodule.finrank_map_le A (U ⊔ W)
    rwa [htop, finrank_top, finrank_pi, Fintype.card_fin] at h
  have hw : finrank ℝ W ≤ (active G J c).card := by
    have h := (extendByZero (active G J c)).finrank_range_le
    simpa [W, finrank_pi] using h
  change m ≤ finrank ℝ U + _
  have h := Submodule.finrank_sup_add_finrank_inf_eq U W
  omega

/-- Deterministic cost on a whole history, from the parent reading identity
and zero residual on the child columns. Each step uses the same H for all
selectors. No sign condition is imposed on either G or H. -/
theorem history [Fintype C] (G H : Matrix B C ℝ) (J : ℕ → Finset B)
    (I : ℕ → Finset C) (p t m : ℕ)
    (hs : ∀ h < t, I (h+1) ⊆ I h)
    (hz : ∀ h < t, ∀ i ∈ J h, ∀ c ∈ I (h+1), H i c = 0)
    (c : ℕ → Fin p → Fin m → C)
    (hc : ∀ h < t, ∀ j k, c h j k ∈ I h)
    (read : ∀ h < t, ∀ j, ∃ A : (B → ℝ) →ₗ[ℝ] (Fin m → ℝ),
      ∀ k, A (keep (J h) ((G+H).col (c h j k))) = Pi.single k 1) :
    p*t*m ≤ p*H.rank + ∑ h ∈ range t, ∑ j, (active G (J h) (c h j)).card := by
  have bound (h : ℕ) (hh : h ∈ range t) :
      p*m ≤ p * loss H (J h) (I h) + ∑ j, (active G (J h) (c h j)).card := by
    have each (j : Fin p) :
        m ≤ loss H (J h) (I h) + (active G (J h) (c h j)).card := by
      obtain ⟨A,hA⟩ := read h (mem_range.mp hh) j
      exact probe G H (J h) (I h) _ (hc h (mem_range.mp hh) j) A hA
    simpa [sum_add_distrib] using (sum_le_sum (s := univ) (fun j _ => each j))
  have s := sum_le_sum bound
  rw [sum_add_distrib, sum_const, card_range, smul_eq_mul, ← mul_sum] at s
  rw [show p*t*m = t*(p*m) by ring]
  exact s.trans (Nat.add_le_add_right (Nat.mul_le_mul_left p (flag_rank H J I t hs hz)) _)

#print axioms ResidualCheck.flag_rank
#print axioms ResidualCheck.probe
#print axioms ResidualCheck.history

end
end ResidualCheck
