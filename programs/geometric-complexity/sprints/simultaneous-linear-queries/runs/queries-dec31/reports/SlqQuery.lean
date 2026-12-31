import SlqComplete

/- The exact optimization problem in the sprint. All scalar indices,
   including unused zero padding, belong to one fixed cubic dictionary. -/
namespace SlqQuery
open Finset
noncomputable section

abbrev Request (u : ℕ) := Fin u → Fin (u^4)
abbrev Square (u : ℕ) := Fin u → Fin u → ℝ
abbrev Index (u : ℕ) := Fin (u^3)
abbrev Store (u : ℕ) := Index u → Square u
abbrev Policy (u : ℕ) := Request u → Finset (Index u)

variable {u : ℕ}

def recovers (D : Store u) (S : Policy u) : Prop :=
  ∃ C : Request u → Index u → Fin u → ℝ,
    ∀ (a : Request u) (W : Square u) (e : Fin u),
      (∑ l ∈ S a, C a l e * (∑ i, ∑ j, D l i j * W i j)) =
        ∑ i, ((a i).val : ℝ) * W i e

def spans (D : Store u) (S : Policy u) : Prop :=
  ∀ (a : Request u) (z : Fin u → ℝ),
    (fun i j => ((a i).val : ℝ) * z j) ∈ Submodule.span ℝ (D '' (S a : Set (Index u)))

theorem coordinates (D : Store u) (s : Finset (Index u)) (x : Square u) :
    x ∈ Submodule.span ℝ (D '' (s : Set (Index u))) ↔
      ∃ c : Index u → ℝ, ∀ i j, (∑ l ∈ s, c l * D l i j) = x i j := by
  rw [Fintype.mem_span_image_iff_exists_fun]
  constructor
  · rintro ⟨c, hc⟩
    let inc : ↥s → Index u := Subtype.val
    let v := Function.extend inc c (fun _ => 0)
    refine ⟨v, fun i j => ?_⟩
    have hv (l : ↥s) : v l = c l :=
      (show Function.Injective inc from Subtype.val_injective).extend_apply _ _ _
    have he := congrFun (congrFun hc i) j
    rw [← sum_coe_sort s (fun l => v l * D l i j)]
    simp only [sum_apply, Pi.smul_apply, smul_eq_mul] at he
    simp_rw [hv]
    exact he
  · rintro ⟨c, hc⟩
    refine ⟨fun l => c l, ?_⟩
    funext i j
    simp only [sum_apply, Pi.smul_apply, smul_eq_mul]
    exact (sum_coe_sort s (fun l => c l * D l i j)).trans (hc i j)

/-- Neither the matrix nor the test vector can alter the chosen list. -/
theorem model (D : Store u) (S : Policy u) : recovers D S ↔ spans D S := by
  constructor
  · rintro ⟨C, valid⟩ a z
    have unit (e i j : Fin u) : (∑ l ∈ S a, C a l e * D l i j) =
        if j = e then ((a i).val : ℝ) else 0 := by
      have h := valid a (fun r c => if i = r then if j = c then 1 else 0 else 0) e
      simpa [mul_ite] using h
    refine (coordinates D _ _).mpr ⟨fun l => ∑ e, z e * C a l e, fun i j => ?_⟩
    simp only [sum_mul, mul_assoc]
    rw [sum_comm]
    simp_rw [← mul_sum, unit]
    simp [mul_ite, mul_comm]
  · intro h
    have eq (a : Request u) (e : Fin u) : ∃ c : Index u → ℝ, ∀ i j,
        (∑ l ∈ S a, c l * D l i j) = if j = e then ((a i).val : ℝ) else 0 := by
      simpa [mul_ite] using (coordinates D _ _).mp (h a (fun j => if j = e then 1 else 0))
    choose c hc using eq
    refine ⟨fun a l e => c a e l, fun a W e => ?_⟩
    simp_rw [mul_sum]
    rw [sum_comm]
    refine sum_congr rfl fun i _ => ?_
    rw [sum_comm]
    simp_rw [← mul_assoc, ← sum_mul, hc]
    simp [ite_mul]

/-- Realize the typed table as a fixed indexed dictionary. A repeated
    matrix may occur at multiple indices and is charged at every used index. -/
theorem indexed {s storage : ℕ} (h : SignedAddress.ListScheme u s storage)
    (cap : storage ≤ u^3) : ∃ (D : Store u) (S : Policy u),
    (∀ a, (S a).card = s) ∧ recovers D S := by
  obtain ⟨T, B, _, _, ht, hb, d, pick, coeff, valid⟩ := h
  obtain ⟨ix⟩ : Nonempty ((T × B) ↪ Index u) :=
    Function.Embedding.nonempty_of_card_le (by rw [hb, Fintype.card_fin]; exact cap)
  let D : Store u := Function.extend ix d (fun _ => 0)
  let f (a : Request u) (l : T) := ix (l, pick a l)
  let C (a : Request u) := Function.extend (f a) coeff (fun _ => 0)
  have hinj (a : Request u) : Function.Injective (f a) :=
    fun _ _ eq => congrArg Prod.fst (ix.injective eq)
  refine ⟨D, fun a => univ.image (f a), fun a => ?_, C, fun a W e => ?_⟩
  · rw [card_image_of_injective _ (hinj a), card_univ, ht]
  · rw [sum_image (fun _ _ _ _ eq => hinj a eq)]
    have hc (l : T) : C a (f a l) = coeff l := (hinj a).extend_apply _ _ _
    have hd (l : T) : D (f a l) = d (l, pick a l) := ix.injective.extend_apply _ _ _
    simp_rw [hc, hd]
    exact valid a W e

#print axioms model
#print axioms indexed

/-- Feasible worst-case budgets under (1). Both choices are made outside
    the universal output-vector quantifier, at a single size. -/
def budgets (u : ℕ) : Set ℕ :=
  {s | ∃ (D : Store u) (S : Policy u), (∀ a, (S a).card ≤ s) ∧ spans D S}

theorem fallback (u : ℕ) : u^2 ∈ budgets u := by
  have h : u^2 ≤ u^3 := by
    by_cases hu : u = 0
    · simp [hu]
    · exact Nat.pow_le_pow_right (by omega) (by decide)
  obtain ⟨ix⟩ : Nonempty ((Fin u × Fin u) ↪ Index u) :=
    Function.Embedding.nonempty_of_card_le (by simpa [Index, pow_two] using h)
  let d (p : Fin u × Fin u) : Square u := fun i j => if p = (i,j) then 1 else 0
  let D : Store u := Function.extend ix d (fun _ => 0)
  let s := univ.image ix
  refine ⟨D, fun _ => s, fun _ => ?_, fun a z => ?_⟩
  · simp [s, card_image_of_injective _ ix.injective, pow_two]
  · let v (p : Fin u × Fin u) := ((a p.1).val : ℝ) * z p.2
    let c := Function.extend ix v (fun _ => 0)
    refine (coordinates D s _).mpr ⟨c, fun i j => ?_⟩
    have hc (p : Fin u × Fin u) : c (ix p) = v p := ix.injective.extend_apply _ _ _
    have hd (p : Fin u × Fin u) : D (ix p) = d p := ix.injective.extend_apply _ _ _
    unfold s
    rw [sum_image (fun _ _ _ _ eq => ix.injective eq)]
    simp_rw [hc, hd]
    simp [d, mul_ite, v]

def T (u : ℕ) := sInf (budgets u)

theorem attained (u : ℕ) : IsLeast (budgets u) (T u) :=
  ⟨Nat.sInf_mem ⟨_, fallback u⟩, fun _ h => Nat.sInf_le h⟩

theorem optimalPolicy (u : ℕ) : ∃ (D : Store u) (S : Policy u),
    (∀ a, (S a).card ≤ T u) ∧ recovers D S := by
  obtain ⟨D, S, hs, hd⟩ := (attained u).1
  exact ⟨D, S, hs, (model D S).mpr hd⟩

theorem rate (u : ℕ) (hu : 0 < u) (big : 1048576 < Nat.log 2 u) :
    Nat.log 2 u * T u ≤ 1048576*u^2 ∧ T u < u^2 := by
  obtain ⟨s, storage, cost, strict, cap, scheme⟩ := SlqComplete.full u hu big
  obtain ⟨D, S, hs, exactness⟩ := indexed scheme cap
  have bound : T u ≤ s := (attained u).2 (show s ∈ budgets u from
    ⟨D, S, fun a => (hs a).le, (model D S).mp exactness⟩)
  exact ⟨(Nat.mul_le_mul_left _ bound).trans cost, bound.trans_lt strict⟩

theorem below (ε : ℝ) (pos : 0 < ε) :
    ∃ U : ℕ, 2 ≤ U ∧ ∀ u : ℕ, U ≤ u → (T u : ℝ) < ε * (u : ℝ)^2 := by
  obtain ⟨r, hr⟩ := exists_nat_gt (1048576 / ε)
  let k := r+1048577
  refine ⟨2^k, (show 2^1 ≤ (2 : ℕ)^k from Nat.pow_le_pow_right (by decide) (by unfold k; omega)),
    fun u hu => ?_⟩
  have hpos := (Nat.two_pow_pos k).trans_le hu
  have hk : k ≤ Nat.log 2 u := Nat.le_log_of_pow_le (by decide) hu
  have big : 1048576 < Nat.log 2 u := by unfold k at hk; omega
  have price : (Nat.log 2 u : ℝ) * T u ≤ 1048576 * (u : ℝ)^2 := by
    exact_mod_cast (rate u hpos big).1
  have scale : 1048576 < (Nat.log 2 u : ℝ) * ε :=
    ((div_lt_iff₀ pos).mp hr).trans_le
      (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr ((Nat.le_add_right r _).trans hk)) pos.le)
  have hp : 0 < (u : ℝ) := Nat.cast_pos.mpr hpos
  have hl : 0 < (Nat.log 2 u : ℝ) := Nat.cast_pos.mpr (by omega)
  apply lt_of_mul_lt_mul_left _ hl.le
  rw [← mul_assoc]
  exact price.trans_lt (mul_lt_mul_of_pos_right scale (pow_pos hp _))

theorem refutation :
    ¬ ∃ c : ℝ, 0 < c ∧ ∃ N : ℕ, ∀ u : ℕ, N ≤ u → c * (u : ℝ)^2 ≤ T u := by
  rintro ⟨c, hc, N, lower⟩
  obtain ⟨U, _, upper⟩ := below c hc
  exact (not_lt_of_ge (lower (max N U) (le_max_left _ _))) (upper _ (le_max_right _ _))

#print axioms attained
#print axioms optimalPolicy
#print axioms rate
#print axioms below
#print axioms refutation

end
end SlqQuery
