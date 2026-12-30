import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.DivisionRing
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-! Selection for two binary data banks. In the application take
|J| = 16q, t = 4q, r = 11q and d = 15q. The number of forbidden
subspaces is polynomial in q and their dimensions are at most 96q². -/

namespace MatrixChoice
open Module Submodule
variable {E J I : Type*} [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E]
  [Fintype J] [Fintype I]
/-- The columns of the outer product of u and the variable right vector. -/
noncomputable def columns (u : E) : (J → ℝ) →ₗ[ℝ] (J → E) where
  toFun v j := v j • u
  map_add' v w := by ext; simp [add_smul]
  map_smul' a v := by ext; simp [mul_smul]

/-- Independent left vectors have independent spaces of matrices even
when the allowed right factor is a different subspace for every vector. -/
theorem charge (K : Submodule ℝ (J → E)) (u : I → E)
    (ind : LinearIndependent ℝ u) :
    (∑ i, finrank ℝ (K.comap (columns (u i)))) ≤ finrank ℝ K := by
  let B (i : I) := K.comap (columns (u i))
  let f : ((i : I) → B i) →ₗ[ℝ] K :=
    { toFun := fun v => ⟨∑ i, columns (u i) (v i).val,
        K.sum_mem fun i _ => (v i).property⟩
      map_add' := by
        intro v w
        apply Subtype.ext
        simp [Finset.sum_add_distrib]
      map_smul' := by
        intro c v
        apply Subtype.ext
        simp [Finset.smul_sum] }
  have inj : Function.Injective f := by
    apply (injective_iff_map_eq_zero f).mpr
    intro v hv
    have e : ∑ i, columns (u i) (v i).val = 0 := congrArg Subtype.val hv
    funext i
    apply Subtype.ext
    funext j
    have atj := congrFun e j
    rw [Finset.sum_apply] at atj
    exact Fintype.linearIndependent_iff.mp ind (fun k => (v k).val j) atj i
  have bound := LinearMap.finrank_le_finrank_of_injective inj
  rw [finrank_pi_fintype] at bound
  exact bound

/-- Even the span of all exceptional left vectors obeys the budget. -/
theorem exceptional (K : Submodule ℝ (J → E)) (r : ℕ) :
    finrank ℝ (span ℝ {u : E | r ≤ finrank ℝ (K.comap (columns u))}) * r ≤
      finrank ℝ K := by
  obtain ⟨s, hs, he, hi⟩ :=
    exists_linearIndependent ℝ {u : E | r ≤ finrank ℝ (K.comap (columns u))}
  letI := hi.finite
  letI := Fintype.ofFinite s
  have card := linearIndependent_iff_card_eq_finrank_span.mp hi
  have same : Set.range (Subtype.val : s → E) = s := by ext; simp
  change Fintype.card s = finrank ℝ (span ℝ (Set.range (Subtype.val : s → E))) at card
  rw [same, he] at card
  rw [← card]
  apply le_trans _ (charge K _ hi)
  have count : Fintype.card s * r = ∑ _ : s, r := by simp
  rw [count]
  exact Finset.sum_le_sum (fun v _ => hs v.property)

noncomputable def bits (v : J → Bool) (j : J) : ℝ := if v j then 1 else 0

/-- A basis selected among the coordinate readings separates even when
the subspace was defined by arbitrary real coefficients. -/
theorem cube (W : Submodule ℝ (J → ℝ)) (s : Finset (J → Bool))
    (hs : ∀ v ∈ s, bits v ∈ W) : s.card ≤ 2 ^ finrank ℝ W := by
  classical
  let read (j : J) : Dual ℝ W := (LinearMap.proj j).comp W.subtype
  obtain ⟨b, hb, he, hi⟩ := exists_linearIndependent ℝ (Set.range read)
  letI := hi.finite
  letI := Fintype.ofFinite b
  have rep : ∀ l : b, ∃ j, read j = l.val := fun l => hb l.property
  choose pos hp using rep
  let project (v : s) (l : b) := v.val (pos l)
  have inj : Function.Injective project := by
    intro v w hx
    let x : W := ⟨bits v.val, hs _ v.property⟩
    let y : W := ⟨bits w.val, hs _ w.property⟩
    have incl : span ℝ b ≤ LinearMap.ker (Dual.eval ℝ W (x-y)) := by
      apply span_le.mpr
      intro f hf
      let l : b := ⟨f, hf⟩
      change l.val (x-y) = 0
      rw [map_sub, ← hp l]
      change bits v.val (pos l) - bits w.val (pos l) = 0
      have e : v.val (pos l) = w.val (pos l) := congrFun hx l
      simp [bits, e]
    rw [he] at incl
    apply Subtype.ext
    funext j
    have h : read j (x-y) = 0 := incl (subset_span (Set.mem_range_self j))
    rw [map_sub] at h
    have eq : bits v.val j = bits w.val j := sub_eq_zero.mp h
    cases ev : v.val j <;> cases ew : w.val j <;> simp [bits, ev, ew] at eq ⊢
  have c := Fintype.card_le_of_injective project inj
  rw [Fintype.card_coe, Fintype.card_fun, Fintype.card_bool] at c
  have d := hi.fintype_card_le_finrank
  rw [Subspace.dual_finrank_eq] at d
  exact c.trans (Nat.pow_le_pow_right (by decide) d)

/-- One vector avoids every listed space when the counting test passes. -/
theorem chooseBits (U : I → Submodule ℝ (J → ℝ)) (d : ℕ)
    (bound : ∀ i, finrank ℝ (U i) ≤ d)
    (room : Fintype.card I * 2 ^ d < 2 ^ Fintype.card J) :
    ∃ v : J → Bool, ∀ i, bits v ∉ U i := by
  classical
  let bad (i : I) := Finset.univ.filter fun v : J → Bool => bits v ∈ U i
  have small (i : I) : (bad i).card ≤ 2^d :=
    (cube (U i) (bad i) (fun _ h => (Finset.mem_filter.mp h).2)).trans
      (Nat.pow_le_pow_right (by decide) (bound i))
  by_contra! h
  have incl : (Finset.univ : Finset (J → Bool)) ⊆ Finset.univ.biUnion bad := by
    intro v _
    obtain ⟨i, hi⟩ := h v
    exact Finset.mem_biUnion.mpr ⟨i, Finset.mem_univ i,
      Finset.mem_filter.mpr ⟨Finset.mem_univ v, hi⟩⟩
  have contra := (Finset.card_le_card incl).trans
    (Finset.card_biUnion_le.trans (Finset.sum_le_sum (fun i _ => small i)))
  apply not_le_of_gt room
  simpa [Fintype.card_fun] using contra


/- Build two lists successively. The first step excludes a whole column
space for each earlier choice. The second only excludes a line. -/
noncomputable def before (V : (J → Bool) → Submodule ℝ E)
    (u : ℕ → J → Bool) (i : ℕ) := (Finset.range i).sup (fun j => V (u j))

omit [Fintype J] in
theorem sequential (V : (J → Bool) → Submodule ℝ E)
    (m t : ℕ) (size : ∀ b, finrank ℝ (V b) ≤ m)
    (P : Submodule ℝ E → (J → Bool) → Prop)
    (step : ∀ U : Submodule ℝ E, finrank ℝ U ≤ t*m → ∃ b, P U b) :
    ∃ u, ∀ i < t, P (before V u i) (u i) := by
  classical
  have dim (u : ℕ → J → Bool) (i : ℕ) : finrank ℝ (before V u i) ≤ i*m := by
    unfold before
    induction i with
    | zero => simp
    | succ i ih =>
      rw [Finset.range_add_one, Finset.sup_insert, Nat.succ_mul, Nat.add_comm (i*m)]
      exact (Submodule.finrank_add_le_finrank_add_finrank _ _).trans
        (Nat.add_le_add (size _) ih)
  suffices ∀ k ≤ t, ∃ u, ∀ i < k, P (before V u i) (u i) from this t le_rfl
  intro k
  induction k with
  | zero => exact fun _ => ⟨fun _ _ => false, fun _ h => (Nat.not_lt_zero _ h).elim⟩
  | succ k ih =>
    intro hk
    have le := Nat.le_of_succ_le hk
    obtain ⟨u, hu⟩ := ih le
    obtain ⟨b, hb⟩ := step (before V u k) ((dim u k).trans (Nat.mul_le_mul_right _ le))
    let w : ℕ → J → Bool := fun j => if j = k then b else u j
    refine ⟨w, ?_⟩
    intro i hi
    have e : before V w i = before V u i := by
      apply Finset.sup_congr rfl
      intro j hj
      have lt := (Finset.mem_range.mp hj).trans_le (Nat.le_of_lt_succ hi)
      simp [w, lt.ne]
    rw [e]
    rcases (Nat.le_of_lt_succ hi).eq_or_lt with rfl | lt
    · simpa [w] using hb
    · simpa [w, lt.ne] using hu i lt

omit [FiniteDimensional ℝ E] [Fintype J] in
/-- Peel off the largest index in a proposed relation. -/
theorem peel (K : Submodule ℝ E) (s : ℕ → E) (V : (J → Bool) → Submodule ℝ E)
    (u : ℕ → J → Bool) (p : ℕ → Prop) (t : ℕ)
    (mem : ∀ i, s i ∈ V (u i))
    (test : ∀ i < t, s i ∈ K ⊔ before V u i → s i = 0 ∧ p i)
    (h : (∑ i ∈ Finset.range t, s i) ∈ K) : ∀ i < t, p i := by
  induction t with
  | zero => exact fun _ h => (Nat.not_lt_zero _ h).elim
  | succ t ih =>
    rw [Finset.sum_range_succ] at h
    have prev : (∑ i ∈ Finset.range t, s i) ∈ before V u t := by
      apply Submodule.sum_mem
      intro i hi
      have le : V (u i) ≤ before V u t :=
        Finset.le_sup (f := fun j => V (u j)) hi
      exact le (mem i)
    have hit : s t ∈ K ⊔ before V u t := by
      have sub := (K ⊔ before V u t).sub_mem
        (Submodule.mem_sup_left h) (Submodule.mem_sup_right prev)
      simpa using sub
    obtain ⟨zero, success⟩ := test t (Nat.lt_succ_self t) hit
    rw [zero, add_zero] at h
    intro i hi
    rcases (Nat.le_of_lt_succ hi).eq_or_lt with rfl | lt
    · exact success
    · exact ih (fun j hj => test j (Nat.lt_succ_of_lt hj)) h i lt

/-- Joint product independence modulo each prescribed space, for arbitrary
real coefficients. The hypothesis on each space budgets the whole earlier
column spaces. The two strict inequalities count excluded binary words. -/
theorem packing (K : I → Submodule ℝ (J → J → ℝ)) (t r d : ℕ)
    (pos : 0 < r)
    (small : ∀ a, finrank ℝ (K a) + t * Fintype.card J ≤ d * r)
    (narrow : r + t ≤ d)
    (first : Fintype.card I * 2^d < 2 ^ Fintype.card J)
    (second : Fintype.card (I × Fin t) * 2^d < 2 ^ Fintype.card J) :
    ∃ u v : ℕ → J → Bool, ∀ (a : I) (c : ℕ → ℕ → ℝ),
      (∑ i ∈ Finset.range t, ∑ j ∈ Finset.range t,
        c i j • columns (bits (u i)) (bits (v j))) ∈ K a →
      ∀ i < t, ∀ j < t, c i j = 0 := by
  let V (b : J → Bool) := LinearMap.range (columns (J := J) (bits b))
  have vsize (b) : finrank ℝ (V b) ≤ Fintype.card J := by
    simpa [V, finrank_pi] using (columns (J := J) (bits b)).finrank_range_le
  have left : ∃ u, ∀ i < t, ∀ a,
      finrank ℝ ((K a ⊔ before V u i).comap (columns (bits (u i)))) ≤ r := by
    apply sequential V (Fintype.card J) t vsize
      (fun U b => ∀ a, finrank ℝ ((K a ⊔ U).comap (columns (bits b))) ≤ r)
    intro U hu
    let bad (a : I) := span ℝ {x : J → ℝ |
      r ≤ finrank ℝ ((K a ⊔ U).comap (columns x))}
    have bound (a : I) : finrank ℝ (bad a) ≤ d := by
      apply Nat.le_of_mul_le_mul_right _ pos
      exact (exceptional (K a ⊔ U) r).trans
        ((Submodule.finrank_add_le_finrank_add_finrank _ _).trans
          ((Nat.add_le_add_left hu _).trans (small a)))
    obtain ⟨b, hb⟩ := chooseBits bad d bound first
    refine ⟨b, fun a => le_of_not_gt fun h => ?_⟩
    exact hb a (subset_span (le_of_lt h))
  obtain ⟨u, hu⟩ := left
  let B (a : I) (i : ℕ) :=
    (K a ⊔ before V u i).comap (columns (bits (u i)))
  let L (b : J → Bool) := LinearMap.range (LinearMap.toSpanSingleton ℝ _ (bits b))
  have lsize (b) : finrank ℝ (L b) ≤ 1 := by
    simpa [L] using (LinearMap.toSpanSingleton ℝ _ (bits b)).finrank_range_le
  have right : ∃ v, ∀ j < t, ∀ e : I × Fin t,
      bits (v j) ∉ B e.1 e.2 ⊔ before L v j := by
    apply sequential L 1 t lsize
      (fun U b => ∀ e : I × Fin t, bits b ∉ B e.1 e.2 ⊔ U)
    intro U hU
    rw [Nat.mul_one] at hU
    exact chooseBits (fun e : I × Fin t => B e.1 e.2 ⊔ U) d
      (fun e => (Submodule.finrank_add_le_finrank_add_finrank _ _).trans
        ((Nat.add_le_add (hu _ e.2.isLt e.1) hU).trans narrow)) second
  obtain ⟨v, hv⟩ := right
  refine ⟨u, v, ?_⟩
  intro a c hall
  let y (i : ℕ) := ∑ j ∈ Finset.range t, c i j • bits (v j)
  let s (i : ℕ) := columns (bits (u i)) (y i)
  have hsum : (∑ i ∈ Finset.range t, s i) ∈ K a := by
    simpa only [s, y, map_sum, map_smul] using hall
  apply peel (K a) s V u (fun i => ∀ j < t, c i j = 0) t
    (fun i => ⟨y i, rfl⟩) _ hsum
  intro i hi hit
  have hy : y i ∈ B a i := hit
  have zero : ∀ j < t, c i j = 0 := by
    apply peel (B a i) (fun j => c i j • bits (v j)) L v
      (fun j => c i j = 0) t (fun j => ⟨c i j, rfl⟩) _ hy
    intro j hj h
    by_cases he : c i j = 0
    · exact ⟨by simp [he], he⟩
    exact (hv j hj (a, ⟨i, hi⟩) (((B a i ⊔ before L v j).smul_mem_iff he).mp h)).elim
  have yz : y i = 0 := Finset.sum_eq_zero
    fun j hj => by rw [zero j (Finset.mem_range.mp hj), zero_smul]
  exact ⟨by simp [s, yz], zero⟩

#print axioms charge
#print axioms exceptional
#print axioms cube
#print axioms chooseBits
#print axioms sequential
#print axioms peel
#print axioms packing
end MatrixChoice
