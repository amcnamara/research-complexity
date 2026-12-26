import Product
import Core
import Mathlib.Analysis.SpecialFunctions.Log.Base

/-!
The finite bound with arbitrary certified binary ceilings L and u.
The conditions r+1 ≤ 2^L and 4/δ ≤ 2^u allow the least such integers.
-/
namespace ProductCheck
open Finset
noncomputable section
variable {α : Type} [Fintype α] [DecidableEq α]

theorem smallError (r L u : ℕ) {δ : ℝ} (hd : 0 < δ)
    (hL : (r:ℝ)+1 ≤ 2^L) (hu : 4/δ ≤ 2^u) :
    (r:ℝ)*(3/4:ℝ)^(4*(L+u)) ≤ δ/4 := by
  have hu' : (1/2:ℝ)^u ≤ δ/4 := by
    rw [one_div, inv_pow, inv_le_iff_one_le_mul₀ (by positivity)]
    linarith [(div_le_iff₀ hd).mp hu]
  calc
    _ ≤ (2:ℝ)^L * ((1/2:ℝ)^(L+u)) := by
      rw [pow_mul]
      exact mul_le_mul (by linarith) (pow_le_pow_left₀ (by norm_num) (by norm_num) _)
        (by positivity) (by positivity)
    _ = (1/2:ℝ)^u := by rw [pow_add, ← mul_assoc, ← mul_pow]; norm_num
    _ ≤ _ := hu'

def kappa (L u : ℕ) (a : ℝ) : ℝ := 256 * ((L:ℝ) + u) / a

theorem kappaLarge {a : ℝ} {L u : ℕ} (ha : 0 < a) (ha1 : a ≤ 1) (hp : 1 ≤ L+u) :
    1 < kappa L u a := by
  have he : (1:ℝ) ≤ L + (u:ℝ) := by exact_mod_cast hp
  exact (lt_div_iff₀ ha).mpr (by linarith)

theorem failure (F : Finset α → ℝ) (decr : Antitone F) (cap : ∀ S, F S ≤ 1)
    (a δ z : ℝ) (ha : 0 < a) (ha1 : a ≤ 1) (hd : 0 < δ)
    (hz : 0 ≤ z) (hz1 : z ≤ 1) (L u h : ℕ)
    (hL : (Fintype.card α:ℝ)+1 ≤ 2^L) (hu : 4/δ ≤ 2^u) (hp : 1 ≤ L+u)
    (mean : ∀ I : Finset α, I.card < h → δ ≤ ∑ T, prob a T * F (I ∪ T)) :
    (∑ T : Finset α, if F T < δ/2 then prob z T else 0) ≤ (kappa L u a * z)^h := by
  let bad (S : Finset α) := F S < δ/2
  letI : DecidablePred bad := fun S => inferInstanceAs (Decidable (F S < δ/2))
  have up : Monotone bad := fun _ _ sub hbad => lt_of_le_of_lt (decr sub) hbad
  let H := univ.filter bad
  let A (I : Finset α) := H.filter (fun T => I ⊆ T)
  let mass (I : Finset α) := ∑ T ∈ A I, prob z T
  let k := kappa L u a
  have hk : 0 < k := lt_trans zero_lt_one (kappaLarge ha ha1 hp)
  have bound (I : Finset α) (_ : I ⊆ univ) : mass I ≤ z^I.card := by
    rw [← above z I, ← sum_filter]
    exact sum_le_sum_of_subset_of_nonneg
      (fun T ht => mem_filter.mpr ⟨mem_univ _, (mem_filter.mp ht).2⟩)
      (fun _ _ _ => nonneg hz hz1 _)
  change (∑ T, if bad T then prob z T else 0) ≤ (k*z)^h
  rw [← sum_filter]
  have e : A ∅ = H := by ext S; simp [A]
  change (∑ T ∈ H, prob z T) ≤ (k*z)^h
  rw [← e]
  change mass ∅ ≤ (k*z)^h
  by_contra! huge
  have trivial : mass ∅ ≤ 1 := by simpa using bound ∅ (empty_subset _)
  have small : k*z ≤ 1 := by
    by_contra! large
    exact (not_le.mpr huge) (trivial.trans (one_le_pow₀ large.le))
  obtain ⟨I, _, short, im, core⟩ :=
    RandomMask.extract univ mass h k z hk hz small bound huge
  let m := fun S : Finset α => prob z S / mass I
  have nn (S) : 0 ≤ m S := div_nonneg (nonneg hz hz1 _) im.le
  have spread (J : Finset α) :
      k^J.card * (∑ S ∈ A I, if J ⊆ S \ I then m S else 0) ≤ 1 := by
    by_cases hj : J ⊆ univ \ I
    · have sub : (A I).filter (fun S => J ⊆ S \ I) ⊆ A (I ∪ J) := by
        intro S hs
        obtain ⟨hs, extra⟩ := mem_filter.mp hs
        obtain ⟨good, inc⟩ := mem_filter.mp hs
        exact mem_filter.mpr ⟨good, union_subset inc (extra.trans sdiff_subset)⟩
      rw [← sum_filter]
      apply (mul_le_mul_of_nonneg_left (sum_le_sum_of_subset_of_nonneg sub
        (fun S _ _ => nn S)) (pow_nonneg hk.le _)).trans
      unfold m
      simp_rw [div_eq_mul_inv]
      rw [← sum_mul, ← div_eq_mul_inv, ← mul_div_assoc, div_le_iff₀ im, one_mul]
      exact core J hj
    · have never (S : Finset α) : ¬ J ⊆ S \ I :=
        fun sub => hj (sub.trans (sdiff_subset_sdiff (subset_univ S) (Subset.refl _)))
      simp [never]
  have fullMass : ∑ S ∈ A I, m S = 1 := by
    unfold m
    simp_rw [div_eq_mul_inv]
    rw [← sum_mul, ← div_eq_mul_inv]
    exact div_self im.ne'
  have enough : reserve (Fintype.card α) < ∑ S ∈ A I, m S := by
    rw [fullMass]
    unfold reserve
    linarith [show (0:ℝ) ≤ (1/4)^(Fintype.card α) by positivity]
  have covers (S) (hs : S ∈ A I) : bad (I ∪ (S \ I)) := by
    have active : bad S := (mem_filter.mp (mem_filter.mp hs).1).2
    apply up _ active
    intro j hj
    by_cases ji : j ∈ I
    · exact mem_union_left _ ji
    · exact mem_union_right _ (mem_sdiff.mpr ⟨hj, ji⟩)
  let n := 4*(L+u)
  let b := a/(n:ℝ)
  have hn : (4:ℝ) ≤ n := by exact_mod_cast (show 4 ≤ n by unfold n; omega)
  have hn' : (0:ℝ) < n := by linarith
  have hb : 0 ≤ b := div_nonneg ha.le hn'.le
  have hb1 : b < 1 := (div_lt_iff₀ hn').mpr (by linarith)
  have rate : b*k = 64 := by
    have he : (0:ℝ) < L + (u:ℝ) := by exact_mod_cast (show 0 < L+u by omega)
    unfold b n k kappa
    push_cast
    field_simp
    ring
  have price : (n:ℝ)*b ≤ a := by
    unfold b
    rw [mul_div_cancel₀ _ hn'.ne']
  have missBound := (compareMiss bad up hb hb1 n a price ha1 I).trans
    ((rounds hb hb1.le hk.le rate up m n (Fintype.card α) (A I) (fun S => S \ I)
      I nn spread (fun _ _ => card_le_univ _) covers enough).trans
      (smallError _ L u hd hL hu))
  have lim : (∑ S, prob a S * F (I ∪ S)) ≤
      (∑ S, prob a S * (if bad (I ∪ S) then 0 else 1)) + δ/2 := by
    calc
      _ ≤ ∑ S, prob a S * ((if bad (I ∪ S) then 0 else 1) + δ/2) := by
        refine sum_le_sum fun S _ => mul_le_mul_of_nonneg_left ?_ (nonneg ha.le ha1 S)
        split
        · rename_i low
          exact le_trans (le_of_lt low) (by simp)
        · linarith [cap (I ∪ S)]
      _ = _ := by simp_rw [mul_add]; rw [sum_add_distrib, ← sum_mul, total, one_mul]
  linarith [mean I short]

def bits (x : ℝ) : ℕ := ⌈Real.logb 2 x⌉₊

lemma certified {x : ℝ} (hx : 0 < x) : x ≤ 2^bits x := by
  have h := (Real.logb_le_iff_le_rpow (show (1:ℝ) < 2 by norm_num) hx).mp
    (Nat.le_ceil (Real.logb 2 x))
  rw [Real.rpow_natCast] at h
  exact h

def scale (r : ℕ) (a δ : ℝ) := kappa (bits (r+1)) (bits (4/δ)) a

lemma bitsPos {δ : ℝ} (hd : 0 < δ) (hd1 : δ ≤ 1) : 1 ≤ bits (4/δ) := by
  have h := certified (show (0:ℝ) < 4/δ by positivity)
  by_contra! sm
  rw [show bits (4/δ) = 0 by omega, pow_zero] at h
  linarith [(div_le_iff₀ hd).mp h]

theorem productBound (F : Finset α → ℝ) (decr : Antitone F) (cap : ∀ S, F S ≤ 1)
    (a δ z : ℝ) (ha : 0 < a) (ha1 : a ≤ 1) (hd : 0 < δ) (hd1 : δ ≤ 1)
    (hz : 0 ≤ z) (hz1 : z ≤ 1) (h : ℕ)
    (mean : ∀ I : Finset α, I.card < h → δ ≤ ∑ T, prob a T * F (I ∪ T)) :
    (∑ T : Finset α, if F T < δ/2 then prob z T else 0) ≤
      (scale (Fintype.card α) a δ * z)^h := by
  exact failure F decr cap a δ z ha ha1 hd hz hz1 _ _ h
    (certified (by positivity)) (certified (by positivity))
    (le_trans (bitsPos hd hd1) (Nat.le_add_left _ _)) mean

#print axioms productBound
#print axioms smallError
#print axioms kappaLarge
#print axioms failure
end
end ProductCheck
