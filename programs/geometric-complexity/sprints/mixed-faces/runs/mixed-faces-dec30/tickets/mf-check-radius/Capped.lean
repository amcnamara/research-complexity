import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
open LinearMap Module Finset

/-! Two dimension tests on the mixed variation of a single label. -/

namespace RadiusCheck
variable {I K : Type} [Fintype I] [Fintype K]

/-- If every nonzero change violates some active inequality, one more
    row than the number of independent changes is necessary. -/
theorem positive [Nonempty I] (A : (I → ℝ) →ₗ[ℝ] (K → ℝ))
    (stop : ∀ x, (∀ k, 0 ≤ A x k) → x = 0) :
    Fintype.card I + 1 ≤ Fintype.card K := by
  have inj : Function.Injective A := LinearMap.ker_eq_bot.mp
    (LinearMap.ker_eq_bot'.mpr fun x hx => stop x (by simp [hx]))
  have h := LinearMap.finrank_le_finrank_of_injective inj
  rw [Module.finrank_pi, Module.finrank_pi] at h
  by_contra! small
  have e : Fintype.card I = Fintype.card K := by omega
  have eq : finrank ℝ (I → ℝ) = finrank ℝ (K → ℝ) := by
    rw [Module.finrank_pi, Module.finrank_pi, e]
  obtain ⟨x, hx⟩ := (LinearMap.injective_iff_surjective_of_finrank_eq_finrank eq).mp inj
    (fun _ => 1)
  have ex := stop x (by simp [hx])
  have hk : Nonempty K := Fintype.card_pos_iff.mp (e ▸ Fintype.card_pos)
  obtain ⟨k⟩ := hk
  have bad := congrFun hx k
  simp [ex] at bad

omit [Fintype K] in
/-- The signed variation can never run to infinity in a direction with
    every coordinate nonpositive. -/
theorem somePos (A : (I → ℝ) →ₗ[ℝ] (K → ℝ)) (C : ℝ)
    (bound : ∀ x, A x = 0 → (∀ i, x i ≤ 1) → ∑ i, |x i| ≤ C)
    {v : I → ℝ} (hv : A v = 0) (nz : v ≠ 0) : ∃ i, 0 < v i := by
  by_contra! nonpos
  obtain ⟨i, hi⟩ : ∃ i, v i < 0 := by
    by_contra! h
    exact nz (funext fun i => le_antisymm (nonpos i) (h i))
  have hc : 0 ≤ C := by simpa using bound 0 (map_zero _) (by simp)
  let t := (C + 1) / (-v i)
  have ht : 0 < t := div_pos (by linarith) (neg_pos.mpr hi)
  have h := bound (t • v) (by rw [map_smul, hv, smul_zero])
    (fun j => (mul_nonpos_of_nonneg_of_nonpos ht.le (nonpos j)).trans zero_le_one)
  have hh := (Finset.single_le_sum (f := fun j => |(t • v) j|)
    (fun j _ => abs_nonneg _) (Finset.mem_univ i)).trans h
  rw [Pi.smul_apply, smul_eq_mul, abs_of_neg (mul_neg_of_pos_of_neg ht hi),
    ← mul_neg, show t * -v i = C+1 from div_mul_cancel₀ _ (neg_ne_zero.mpr hi.ne)] at hh
  linarith

/-- Keep moving in a kernel direction until another upper bound binds.
    The number of tight coordinates can only increase. -/
theorem capped (A : (I → ℝ) →ₗ[ℝ] (K → ℝ)) (C : ℝ)
    (bound : ∀ x, A x = 0 → (∀ i, x i ≤ 1) → ∑ i, |x i| ≤ C) :
    2 * ((Fintype.card I : ℝ) - Fintype.card K) ≤ C := by
  classical
  let S := {x : I → ℝ // A x = 0 ∧ (∀ i, x i ≤ 1) ∧ ∑ i, x i ≤ 0}
  let hits (x : I → ℝ) := univ.filter (fun i => x i = 1)
  let R := Set.range (fun x : S => hits x.val)
  let origin : S := ⟨0, by simp⟩
  letI : Nonempty R := ⟨⟨_, origin, rfl⟩⟩
  obtain ⟨⟨_, x, rfl⟩, maxHit⟩ := Finite.exists_max (fun u : R => u.val.card)
  let T := hits x.val
  let B : (I → ℝ) →ₗ[ℝ] (K → ℝ) × (T → ℝ) :=
    A.prod (LinearMap.pi fun i : T => LinearMap.proj i.val)
  have eliminate (v : I → ℝ) (hv : A v = 0) (zero : ∀ i ∈ T, v i = 0)
      (dec : ∑ i, v i ≤ 0) : v = 0 := by
    by_contra nz
    let U := univ.filter (fun i => 0 < v i)
    obtain ⟨i, hi⟩ := somePos A C bound hv nz
    have une : U.Nonempty := ⟨i, mem_filter.mpr ⟨mem_univ _, hi⟩⟩
    let step := fun i => (1 - x.val i) / v i
    obtain ⟨j, hj, hmin⟩ := Finset.exists_min_image U step une
    have pos := (mem_filter.mp hj).2
    have out : j ∉ T := fun h => pos.ne' (zero j h)
    have ht : 0 ≤ step j := div_nonneg (sub_nonneg.mpr (x.prop.2.1 j)) pos.le
    let y := x.val + step j • v
    have up (k : I) : y k ≤ 1 := by
      change x.val k + step j * v k ≤ 1
      by_cases h : 0 < v k
      · exact le_sub_iff_add_le'.mp ((le_div_iff₀ h).mp
          (hmin k (mem_filter.mpr ⟨mem_univ _, h⟩)))
      · linarith [x.prop.2.1 k, mul_nonpos_of_nonneg_of_nonpos ht (le_of_not_gt h)]
    have sum : ∑ k, y k ≤ 0 := by
      simp only [y, Pi.add_apply, Pi.smul_apply, smul_eq_mul, sum_add_distrib, ← mul_sum]
      exact add_nonpos x.prop.2.2 (mul_nonpos_of_nonneg_of_nonpos ht dec)
    let z : S := ⟨y, by simp [y, hv, x.prop.1], up, sum⟩
    have sub : T ⊂ hits y := by
      refine ⟨fun k hk => mem_filter.mpr ⟨mem_univ _, ?_⟩, ?_⟩
      · simp [y, zero k hk, (mem_filter.mp hk).2]
      · intro rev
        apply out
        apply rev
        apply mem_filter.mpr
        refine ⟨mem_univ _, ?_⟩
        change x.val j + ((1 - x.val j) / v j) * v j = 1
        rw [div_mul_cancel₀ _ pos.ne']
        ring
    exact not_le_of_gt (Finset.card_lt_card sub) (maxHit ⟨_, z, rfl⟩)
  have inj : Function.Injective B := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro v hv
    have h : A v = 0 := congrArg Prod.fst hv
    have zero : ∀ i ∈ T, v i = 0 := fun i hi => congrFun (congrArg Prod.snd hv) ⟨i, hi⟩
    rcases le_total (∑ i, v i) 0 with hsum | hsum
    · exact eliminate v h zero hsum
    · exact neg_eq_zero.mp (eliminate (-v) (by simp [h]) (fun i hi => by simp [zero i hi])
        (by simpa using hsum))
  have dim := LinearMap.finrank_le_finrank_of_injective inj
  rw [Module.finrank_prod, Module.finrank_pi, Module.finrank_pi, Module.finrank_pi,
    Fintype.card_coe] at dim
  have tally : (T.card : ℝ) * 2 ≤ ∑ i, (|x.val i| + x.val i) := by
    calc
      _ = ∑ _i ∈ T, (2:ℝ) := by simp
      _ = ∑ i ∈ T, (|x.val i| + x.val i) := by
        apply Finset.sum_congr rfl
        intro i hi
        rw [(mem_filter.mp hi).2, abs_one]
        norm_num
      _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg (subset_univ T)
        (fun i _ _ => by linarith [neg_le_abs (x.val i)])
  rw [sum_add_distrib] at tally
  have d : (Fintype.card I : ℝ) ≤ Fintype.card K + (T.card : ℝ) := by exact_mod_cast dim
  linarith [bound x.val x.prop.1 x.prop.2.1, x.prop.2.2]

#print axioms positive
#print axioms capped
end RadiusCheck
