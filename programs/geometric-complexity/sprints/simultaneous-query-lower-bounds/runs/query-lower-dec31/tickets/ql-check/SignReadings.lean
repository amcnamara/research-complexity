import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Log

/- Independent check of the structural claims in TRANSFER.md.
   Rows are indexed by Fin m, outputs by Fin j, and scalar readings by Fin L. -/
noncomputable section
namespace SignReadings

open LinearMap Module
variable {m j L : ℕ}

abbrev Word (m : ℕ) := Fin m → Bool
abbrev Data (m j : ℕ) := Fin m → Fin j → ℝ
abbrev Table (m j : ℕ) := Word m → Fin j → ℝ

def sign (x : Word m) (r : Fin m) : ℝ := if x r then 1 else -1

private theorem orthogonal (r k : Fin m) :
    ∑ x : Word m, sign x r * sign x k =
      if r = k then (Fintype.card (Word m) : ℝ) else 0 := by
  by_cases h : r = k
  · subst k
    have sq (x : Word m) : sign x r * sign x r = 1 := by
      cases e : x r <;> simp [sign, e]
    simp [sq]
  rw [if_neg h]
  let flip (x : Word m) : Word m := fun i => if i = r then !(x i) else x i
  have invol : Function.Involutive flip := by
    intro x
    funext i
    by_cases e : i = r <;> simp [flip, e]
  have neg (x : Word m) : sign (flip x) r = -sign x r := by
    cases e : x r <;> simp [sign, flip, e]
  have fix (x : Word m) : sign (flip x) k = sign x k := by
    simp [sign, flip, Ne.symm h]
  have eq := Equiv.sum_comp (Function.Involutive.toPerm flip invol) (fun x => sign x r * sign x k)
  change (∑ x, sign (flip x) r * sign (flip x) k) = _ at eq
  simp only [neg, fix, neg_mul, Finset.sum_neg_distrib] at eq
  exact add_self_eq_zero.mp (neg_eq_iff_add_eq_zero.mp eq)

def evaluate : Data m j →ₗ[ℝ] Table m j where
  toFun W x b := ∑ r, sign x r * W r b
  map_add' W Z := by ext; simp [mul_add, Finset.sum_add_distrib]
  map_smul' c W := by ext; simp [Finset.mul_sum, mul_left_comm]

def coeff : Table m j →ₗ[ℝ] Data m j where
  toFun f r b := (Fintype.card (Word m) : ℝ)⁻¹ * ∑ x, sign x r * f x b
  map_add' f g := by ext; simp [mul_add, Finset.sum_add_distrib]
  map_smul' c f := by ext; simp [Finset.mul_sum, mul_left_comm]

theorem coeff_evaluate (W : Data m j) : coeff (evaluate W) = W := by
  funext r b
  have nz : (Fintype.card (Word m) : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr Fintype.card_ne_zero
  change _ * (∑ x, sign x r * ∑ k, sign x k * W k b) = W r b
  have total : (∑ x, sign x r * ∑ k, sign x k * W k b) =
      (Fintype.card (Word m) : ℝ) * W r b := by
    simp only [Finset.mul_sum, ← mul_assoc]
    rw [Finset.sum_comm]
    simp_rw [← Finset.sum_mul, orthogonal]
    simp [ite_mul]
  rw [total, inv_mul_cancel_left₀ nz]

theorem evaluate_injective : Function.Injective (evaluate (m := m) (j := j)) :=
  Function.LeftInverse.injective coeff_evaluate

def residual : Table m j →ₗ[ℝ] Table m j := LinearMap.id - evaluate.comp coeff

theorem ker_residual : ker (residual (m := m) (j := j)) = range evaluate := by
  ext f
  rw [mem_ker, residual, LinearMap.sub_apply, id_apply, comp_apply, sub_eq_zero]
  constructor
  · exact fun h => ⟨coeff f, h.symm⟩
  · rintro ⟨W, rfl⟩
    rw [coeff_evaluate]

abbrev columns (v : Fin L → Table m j) := Fintype.linearCombination ℝ v

def dropRank (v : Fin L → Table m j) : ℕ :=
  finrank ℝ (range (columns v)) - finrank ℝ (range (residual.comp (columns v)))

/-- Restrict the residual map to the column space before taking its kernel. -/
theorem dimension (v : Fin L → Table m j) :
    dropRank v = finrank ℝ (range (columns v) ⊓ range evaluate : Submodule ℝ (Table m j)) := by
  let V := range (columns v)
  have h := (residual.domRestrict V).finrank_range_add_finrank_ker
  rw [range_domRestrict, ker_domRestrict, ← V.finrank_map_subtype_eq,
      Submodule.map_comap_subtype, ker_residual] at h
  unfold dropRank
  rw [range_comp, ← h, Nat.add_sub_cancel_left]

def active (v : Fin L → Table m j) (x : Word m) : Finset (Fin L) :=
  Finset.univ.filter fun i => v i x ≠ 0

/-- The same linear map supplies the readings at all requests. -/
theorem realize (v : Fin L → Table m j) :
    ∃ E : Submodule ℝ (Data m j), finrank ℝ E = dropRank v ∧
      ∃ read : E →ₗ[ℝ] (Fin L → ℝ), ∀ (W : E) (x : Word m),
        (∑ i ∈ active v x, read W i • v i x) = evaluate W.val x := by
  let E := (range (columns v)).comap evaluate
  refine ⟨E, ?_, ?_⟩
  · rw [dimension, (E.equivMapOfInjective evaluate evaluate_injective).finrank_eq]
    unfold E
    rw [Submodule.map_comap_eq, inf_comm]
  · let into := (evaluate.domRestrict E).codRestrict (range (columns v)) (fun W => W.property)
    obtain ⟨g, hg⟩ := (columns v).rangeRestrict.exists_rightInverse_of_surjective
      (columns v).range_rangeRestrict
    refine ⟨g.comp into, ?_⟩
    intro W x
    have factor : columns v ((g.comp into) W) = evaluate W.val :=
      congrArg Subtype.val (LinearMap.congr_fun hg (into W))
    have full := congrFun factor x
    simp only [columns, Fintype.linearCombination_apply, Finset.sum_apply, Pi.smul_apply] at full
    refine Eq.trans (Finset.sum_subset (Finset.subset_univ _) ?_) full
    intro i _ hi
    simp [active] at hi
    simp [hi]

/-- A decoder takes only the entries of its own set. Each label has a vector
    coefficient obtained by restricting its coordinate vector to that set. -/
def weight (s : Finset (Fin L)) (d : (s → ℝ) →ₗ[ℝ] (Fin j → ℝ)) (i : Fin L) :=
  d fun k => if i = k.val then 1 else 0

private theorem outside (s : Finset (Fin L)) (d : (s → ℝ) →ₗ[ℝ] (Fin j → ℝ))
    {i : Fin L} (h : i ∉ s) : weight s d i = 0 := by
  have he : (fun k : s => if i = k.val then (1 : ℝ) else 0) = 0 := by
    funext k
    have hn : i ≠ k.val := fun eq => h (eq.symm ▸ k.property)
    simp [hn]
  rw [weight, he, map_zero]

private theorem expand (s : Finset (Fin L)) (d : (s → ℝ) →ₗ[ℝ] (Fin j → ℝ))
    (y : Fin L → ℝ) : (∑ i, y i • weight s d i) = d (fun i => y i.val) := by
  simp only [weight, ← map_smul, ← map_sum]
  congr 1
  funext k
  simp [Finset.sum_apply, mul_ite]

/-- Each decoder acts on the actual restriction of the fixed vector of readings. -/
theorem recover (E : Submodule ℝ (Data m j)) (read : E →ₗ[ℝ] (Fin L → ℝ))
    (S : Word m → Finset (Fin L)) (decode : ∀ x, (S x → ℝ) →ₗ[ℝ] (Fin j → ℝ))
    (exactly : ∀ (W : E) x, decode x (fun i => read W i.val) = evaluate W.val x) :
    ∃ v : Fin L → Table m j, finrank ℝ E ≤ dropRank v ∧ ∀ x, active v x ⊆ S x := by
  let v : Fin L → Table m j := fun i x => weight (S x) (decode x) i
  refine ⟨v, ?_, ?_⟩
  · have hinj : Function.Injective (evaluate.domRestrict E) :=
      evaluate_injective.comp E.subtype_injective
    rw [dimension, ← finrank_range_of_inj hinj]
    apply Submodule.finrank_mono
    rintro _ ⟨W, rfl⟩
    refine ⟨⟨read W, ?_⟩, ⟨W.val, rfl⟩⟩
    funext x
    simp only [columns, Fintype.linearCombination_apply, Finset.sum_apply, Pi.smul_apply]
    exact (expand (S x) (decode x) (read W)).trans (exactly W x)
  · intro x i hi
    by_contra h
    exact (Finset.mem_filter.mp hi).2 (outside _ _ h)

private theorem full (v : Fin L → Table m j)
    (h : range evaluate ≤ range (columns v)) : dropRank v = m * j := by
  rw [dimension, inf_eq_right.mpr h, finrank_range_of_inj evaluate_injective]
  simp [Data, finrank_pi_fintype]

/-- Lists and decoders outside the grid are arbitrary and never used. -/
theorem grid {u T : ℕ} (hu : 2 ≤ u)
    (read : Data u u →ₗ[ℝ] (Fin L → ℝ))
    (S : (Fin u → ℕ) → Finset (Fin L)) (decode : ∀ a, (S a → ℝ) →ₗ[ℝ] (Fin u → ℝ))
    (access : ∀ a : Fin u → ℕ, (∀ r, a r < u ^ 4) → (S a).card ≤ T)
    (answer : ∀ a : Fin u → ℕ, (∀ r, a r < u ^ 4) → ∀ W b,
      decode a (fun i => read W i.val) b = ∑ r, (a r : ℝ) * W r b) :
    ∃ v : Fin L → Table u u, dropRank v = u * u ∧ ∀ x, (active v x).card ≤ 2 * T := by
  let p (x : Word u) (r : Fin u) : ℕ := if x r then 1 else 0
  let n (x : Word u) (r : Fin u) : ℕ := if x r then 0 else 1
  have h : 1 < u ^ 4 := Nat.one_lt_pow (by decide) hu
  have hp (x : Word u) (r : Fin u) : p x r < u ^ 4 := by unfold p; split <;> omega
  have hn (x : Word u) (r : Fin u) : n x r < u ^ 4 := by unfold n; split <;> omega
  let c (a : Fin u → ℕ) := weight (S a) (decode a)
  have row (a : Fin u → ℕ) (ha : ∀ r, a r < u ^ 4) (W : Data u u) (b : Fin u) :
      (∑ i, read W i * c a i b) = ∑ r, (a r : ℝ) * W r b := by
    have he := congrFun (expand (S a) (decode a) (read W)) b
    simpa only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, c] using he.trans (answer a ha W b)
  let v : Fin L → Table u u := fun i x => c (p x) i - c (n x) i
  refine ⟨v, full v ?_, ?_⟩
  · rintro _ ⟨W, rfl⟩
    refine ⟨read W, ?_⟩
    funext x b
    simp only [columns, Fintype.linearCombination_apply, Finset.sum_apply, Pi.smul_apply,
      smul_eq_mul, v, Pi.sub_apply, mul_sub, Finset.sum_sub_distrib]
    rw [row _ (hp x), row _ (hn x), ← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro r _
    cases e : x r <;> simp [p, n, e, sign]
  · intro x
    have sp := access _ (hp x)
    have sn := access _ (hn x)
    have sub : active v x ⊆ S (p x) ∪ S (n x) := by
      intro i hi
      by_contra hi'
      rw [Finset.mem_union, not_or] at hi'
      simp [active, v, c, outside _ (decode (p x)) hi'.1, outside _ (decode (n x)) hi'.2] at hi
    exact (Finset.card_le_card sub).trans ((Finset.card_union_le _ _).trans
      (by rw [two_mul]; exact Nat.add_le_add sp sn))

/-- Exact blocks, with the positive-integer ceiling written as 1 + (u - 1)/h. -/
theorem blocks {u : ℕ} (hu : 2 ≤ u) :
    ∃ L : ℕ, 1 ≤ L ∧ L ≤ u ^ 3 ∧ ∃ v : Fin L → Table u u, dropRank v = u * u ∧
      ∀ x, (active v x).card = u * ((u - 1) / Nat.log 2 u + 1) := by
  classical
  let h := Nat.log 2 u
  have ph : 0 < h := Nat.log_pos (by decide) hu
  let q := (u - 1) / h + 1
  have hq : q ≤ u := by
    have := Nat.div_le_self (u - 1) h
    unfold q
    omega
  -- Quotients name blocks. Remainders distinguish rows within each block.
  let part (r : Fin u) : Fin q :=
    ⟨r.val / h, Nat.lt_succ_of_le (Nat.div_le_div_right (by omega))⟩
  let B (i : Fin q) := {r : Fin u // part r = i}
  have size (i : Fin q) : Fintype.card (B i) ≤ h := by
    let pos (r : B i) : Fin h := ⟨r.val.val % h, Nat.mod_lt _ ph⟩
    rw [← Fintype.card_fin h]
    apply Fintype.card_le_of_injective pos
    intro r s eq
    have d : r.val.val / h = s.val.val / h :=
      congrArg Fin.val (r.property.trans s.property.symm)
    have a : r.val.val % h = s.val.val % h := congrArg Fin.val eq
    apply Subtype.ext
    apply Fin.ext
    exact (Nat.mod_add_div _ h).symm.trans (by rw [a, d, Nat.mod_add_div])
  let Pattern (i : Fin q) := B i → Bool
  let Label := Σ i : Fin q, Pattern i × Fin u
  let e := Fintype.equivFin Label
  let pat (x : Word u) (i : Fin q) : Pattern i := fun r => x r.val
  let raw (d : Label) (x : Word u) : Fin u → ℝ :=
    if d.2.1 = pat x d.1 then (fun k => if d.2.2 = k then 1 else 0) else 0
  let v : Fin (Fintype.card Label) → Table u u := fun l => raw (e.symm l)
  refine ⟨Fintype.card Label, ?_, ?_, v, full v ?_, ?_⟩
  · let r : Fin u := ⟨0, by omega⟩
    letI : Nonempty Label := ⟨⟨part r, (fun _ => false), r⟩⟩
    exact Fintype.card_pos
  · simp only [Label, Pattern, Fintype.card_sigma, Fintype.card_prod, Fintype.card_fun,
      Fintype.card_bool, Fintype.card_fin]
    calc
      _ ≤ ∑ _i : Fin q, u * u := by
        apply Finset.sum_le_sum
        intro i _
        apply Nat.mul_le_mul_right
        exact (Nat.pow_le_pow_right (by decide) (size i)).trans
          (Nat.pow_log_le_self 2 (by omega))
      _ = q * (u * u) := by simp
      _ ≤ u * (u * u) := Nat.mul_le_mul_right _ hq
      _ = u ^ 3 := by rw [pow_succ, pow_two, mul_assoc]
  · rintro _ ⟨W, rfl⟩
    -- For each matrix entry use signed coefficients from its own block.
    let w (r : Fin u) (p : Pattern (part r)) : ℝ := if p ⟨r, rfl⟩ then 1 else -1
    have eq : evaluate W = ∑ r, ∑ b, ∑ p : Pattern (part r),
        (w r p * W r b) • raw ⟨part r, p, b⟩ := by
      funext x k
      change (∑ r, sign x r * W r k) = _
      simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
      apply Finset.sum_congr rfl
      intro r _
      rw [Finset.sum_eq_single k]
      · rw [Finset.sum_eq_single (pat x (part r))]
        · simp [raw, w, pat, sign]
        · intro p _ hp
          simp [raw, hp]
        · simp
      · intro b _ hb
        apply Finset.sum_eq_zero
        intro p _
        by_cases hp : p = pat x (part r) <;> simp [raw, hp, hb]
      · simp
    rw [eq, columns, Fintype.range_linearCombination]
    refine Submodule.sum_mem _ fun r _ => Submodule.sum_mem _ fun b _ =>
      Submodule.sum_mem _ fun p _ => Submodule.smul_mem _ _ (Submodule.subset_span ?_)
    exact ⟨e ⟨part r, p, b⟩, by simp [v]⟩
  · -- Only the matching pattern contributes for each block and output.
    intro x
    have test (d : Label) : v (e d) x ≠ 0 ↔ d.2.1 = pat x d.1 := by
      change raw (e.symm (e d)) x ≠ 0 ↔ _
      rw [Equiv.symm_apply_apply]
      by_cases b : d.2.1 = pat x d.1
      · refine iff_of_true (fun bad => ?_) b
        simpa [raw, b] using congrFun bad d.2.2
      · simp [raw, b]
    rw [active, Finset.card_filter, ← Equiv.sum_comp e]
    simp_rw [test]
    rw [Fintype.sum_sigma]
    change _ = u * q
    rw [show u * q = ∑ _i : Fin q, u by simp [Nat.mul_comm]]
    apply Finset.sum_congr rfl
    intro i _
    rw [Fintype.sum_prod_type, Finset.sum_eq_single (pat x i)]
    · simp
    · intro p _ hp
      simp [hp]
    · simp

#print axioms dimension
#print axioms realize
#print axioms recover
#print axioms grid
#print axioms blocks

end SignReadings
end
