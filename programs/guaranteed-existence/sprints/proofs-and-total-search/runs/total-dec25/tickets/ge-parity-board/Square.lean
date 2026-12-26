import Mathlib.Analysis.MeanInequalities
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Tactic.Linarith

open Finset Real
open scoped Classical
noncomputable section
namespace BoardReplication

variable {I R X : Type*} [Fintype I] [DecidableEq I] [DecidableEq R]

/-! A square counting bound by averaging prefix weights over all reveal orders. -/

def available (A : I → Finset R) (f : I ≃ R) (o : I → ℕ) (i : I) :=
  (A i).filter fun r => ∀ j, o j < o i → f j ≠ r

omit [DecidableEq I] in
lemma owns {A : I → Finset R} {f : I ≃ R} (o : I → ℕ) (i : I)
    (h : f i ∈ A i) : f i ∈ available A f o i :=
  mem_filter.mpr ⟨h, fun _j hj he => (ne_of_lt hj) (congrArg o (f.injective he))⟩

/-- The remaining positions form s. Within Y, earlier choices have been fixed. -/
lemma prefix_bound (A : I → Finset R) (g : X → I ≃ R) (hg : Function.Injective g)
    (ok : ∀ x i, g x i ∈ A i) (o : I → ℕ) (s : Finset I) (Y : Finset X)
    (agree : ∀ x ∈ Y, ∀ y ∈ Y, ∀ j ∉ s, g x j = g y j) :
    (∑ x ∈ Y, ∏ i ∈ s, ((available A (g x) o i).card : ℝ)⁻¹) ≤ 1 := by
  induction s using Finset.strongInductionOn generalizing Y with
  | _ s ih =>
    rcases s.eq_empty_or_nonempty with rfl | hs
    · have hy : Y.card ≤ 1 := card_le_one.mpr fun x hx y hy =>
        hg (Equiv.ext fun j => agree x hx y hy j (by simp))
      simpa using (show (Y.card : ℝ) ≤ 1 by exact_mod_cast hy)
    rcases Y.eq_empty_or_nonempty with rfl | ⟨y,hy⟩
    · simp
    obtain ⟨i,hi,hmin⟩ := exists_min_image s o hs
    let B := available A (g y) o i
    have hB : 0 < (B.card : ℝ) := by
      exact_mod_cast card_pos.mpr (show B.Nonempty from ⟨_,owns o i (ok y i)⟩)
    have fixed (x : X) (hx : x ∈ Y) : available A (g x) o i = B := by
      refine filter_congr fun r _ => ?_
      exact forall_congr' fun j => forall_congr' fun h =>
        by rw [agree x hx y hy j (fun hj => (not_lt_of_ge (hmin j hj)) h)]
    have maps : ∀ x ∈ Y, (fun z => g z i) x ∈ B := by
      intro x hx
      rw [← fixed x hx]
      exact owns o i (ok x i)
    rw [← sum_fiberwise_of_maps_to maps]
    calc
      _ ≤ ∑ _r ∈ B, (B.card : ℝ)⁻¹ := by
        refine sum_le_sum fun r _ => ?_
        let U := Y.filter fun x => g x i = r
        have step : ∀ x ∈ U, ∀ z ∈ U, ∀ j ∉ s.erase i, g x j = g z j := by
          intro x hx z hz j hj
          obtain ⟨hx,ex⟩ := mem_filter.mp hx
          obtain ⟨hz,ez⟩ := mem_filter.mp hz
          by_cases h : j = i
          · subst j
            exact ex.trans ez.symm
          exact agree x hx z hz j fun hh => hj (mem_erase.mpr ⟨h,hh⟩)
        calc
          _ = (B.card : ℝ)⁻¹ *
              ∑ x ∈ U, ∏ j ∈ s.erase i, ((available A (g x) o j).card : ℝ)⁻¹ := by
            rw [mul_sum]
            refine sum_congr rfl fun x hx => ?_
            rw [← fixed x (mem_filter.mp hx).1]
            exact (mul_prod_erase _ (fun j => ((available A (g x) o j).card : ℝ)⁻¹) hi).symm
          _ ≤ _ := mul_le_of_le_one_right (by positivity) (ih _ (erase_ssubset hi) U step)
      _ = 1 := by rw [sum_const, nsmul_eq_mul, mul_inv_cancel₀ hB.ne']

def rate (n : ℕ) : ℝ := log (n.factorial : ℝ) / n

def remaining (V : Finset I) (o : I → ℕ) (i : I) :=
  (V.filter fun j => o i ≤ o j).card

omit [Fintype I] in
lemma rank_product (V : Finset I) (o : I → ℕ) (ho : Function.Injective o) :
    (∑ i ∈ V, log (remaining V o i : ℝ)) = log (V.card.factorial : ℝ) := by
  induction V using Finset.strongInductionOn with
  | _ V ih =>
    rcases V.eq_empty_or_nonempty with rfl | hv
    · simp
    obtain ⟨i, hi, hmin⟩ := exists_min_image V o hv
    have first : remaining V o i = V.card :=
      congrArg card (filter_true_of_mem hmin)
    have later (j : I) (hj : j ∈ V.erase i) :
        remaining V o j = remaining (V.erase i) o j := by
      apply congrArg card
      ext k
      simp only [mem_filter, mem_erase]
      constructor
      · rintro ⟨hk,h⟩
        refine ⟨⟨?_,hk⟩,h⟩
        rintro rfl
        exact (mem_erase.mp hj).1 (ho (le_antisymm h (hmin j (mem_erase.mp hj).2)))
      · exact fun h => ⟨h.1.2,h.2⟩
    have hfact : V.card.factorial = V.card * (V.erase i).card.factorial := by
      have hc := card_erase_add_one hi
      exact (congrArg Nat.factorial hc.symm).trans (by rw [Nat.factorial_succ, hc])
    have hv' : (V.card : ℝ) ≠ 0 := by exact_mod_cast (card_pos.mpr hv).ne'
    have hf : ((V.erase i).card.factorial : ℝ) ≠ 0 := by exact_mod_cast Nat.factorial_ne_zero _
    rw [← sum_erase_add _ _ hi, first, hfact, Nat.cast_mul, log_mul hv' hf,
      ← ih _ (erase_ssubset hi), add_comm]
    congr 1
    exact sum_congr rfl fun j hj => by rw [later j hj]

def reveal (σ : Equiv.Perm I) (i : I) : ℕ :=
  (Fintype.equivFin I (σ i)).val

lemma rank_mean (V : Finset I) {i : I} (hi : i ∈ V) :
    (∑ σ : Equiv.Perm I, log (remaining V (reveal σ) i : ℝ)) =
      (Fintype.card (Equiv.Perm I) : ℝ) * rate V.card := by
  have same (j : I) (hj : j ∈ V) :
      (∑ σ : Equiv.Perm I, log (remaining V (reveal σ) i : ℝ)) =
        ∑ σ : Equiv.Perm I, log (remaining V (reveal σ) j : ℝ) := by
    rw [← Equiv.sum_comp (Equiv.mulRight (Equiv.swap i j))
      (fun σ : Equiv.Perm I => log (remaining V (reveal σ) i : ℝ))]
    refine sum_congr rfl fun σ _ => ?_
    congr 2
    refine card_equiv (Equiv.swap i j) fun x => ?_
    have h : x ∈ V ↔ Equiv.swap i j x ∈ V := by
      rw [Equiv.swap_apply_def]
      by_cases h : x = i
      · simp [h, hi, hj]
      by_cases h' : x = j
      · rw [if_neg h, if_pos h', h']
        simp [hi, hj]
      simp [h, h']
    simp only [mem_filter, h, reveal, Equiv.coe_mulRight, Equiv.Perm.mul_apply,
      Equiv.swap_apply_left]
  have hc : (V.card : ℝ) ≠ 0 := by
    exact_mod_cast (card_pos.mpr (show V.Nonempty from ⟨i,hi⟩)).ne'
  rw [rate, ← mul_div_assoc, eq_div_iff hc, mul_comm _ (V.card : ℝ)]
  calc
    _ = ∑ j ∈ V, ∑ σ : Equiv.Perm I, log (remaining V (reveal σ) j : ℝ) := by
      rw [← nsmul_eq_mul, ← sum_const]
      exact sum_congr rfl same
    _ = _ := by
      rw [sum_comm]
      have eq (σ : Equiv.Perm I) := rank_product V (reveal σ)
        (fun x y e => σ.injective ((Fintype.equivFin I).injective (Fin.ext e)))
      simp only [eq, sum_const, card_univ, nsmul_eq_mul]

lemma log_available (A : I → Finset R) (f : I ≃ R) (i : I) (ok : f i ∈ A i) :
    (∑ σ : Equiv.Perm I, log ((available A f (reveal σ) i).card : ℝ)) =
      (Fintype.card (Equiv.Perm I) : ℝ) * rate (A i).card := by
  let V := (A i).image f.symm
  have hi : i ∈ V := mem_image.mpr ⟨f i,ok,f.symm_apply_apply _⟩
  have hc : V.card = (A i).card := card_image_of_injective _ f.symm.injective
  rw [← hc, ← rank_mean V hi]
  refine sum_congr rfl fun σ _ => ?_
  congr 2
  refine card_equiv f.symm fun r => ?_
  have iff : f.symm r ∈ V ↔ r ∈ A i := by
    simp [V, f.symm.injective.eq_iff]
  simp only [available, mem_filter, iff]
  refine and_congr_right fun _ => ⟨fun h => le_of_not_gt fun e =>
    h _ e (f.apply_symm_apply r), ?_⟩
  intro h j hj he
  rw [← he, f.symm_apply_apply] at h
  exact (not_lt_of_ge h) hj

/-- A finite family of distinct allowed bijections, including the empty family. -/
theorem square [Fintype X] (A : I → Finset R) (g : X → I ≃ R)
    (hg : Function.Injective g) (ok : ∀ x i, g x i ∈ A i) :
    (Fintype.card X : ℝ) ≤ exp (∑ i, rate (A i).card) := by
  let N : ℝ := Fintype.card (Equiv.Perm I)
  let S := ∑ i, rate (A i).card
  let w (x : X) (σ : Equiv.Perm I) :=
    ∏ i, ((available A (g x) (reveal σ) i).card : ℝ)⁻¹
  have pre (σ : Equiv.Perm I) : (∑ x, w x σ) ≤ 1 :=
    prefix_bound A g hg ok _ _ _ fun _ _ _ _ j hj => False.elim (hj (mem_univ j))
  have avg (x : X) : N ≤ ∑ σ, exp S * w x σ := by
    have hp (σ : Equiv.Perm I) (i : I) : 0 < ((available A (g x) (reveal σ) i).card : ℝ)⁻¹ :=
      inv_pos.mpr (Nat.cast_pos.mpr (card_pos.mpr ⟨_,owns _ _ (ok x i)⟩))
    have hlog : (∑ σ, log (exp S * w x σ)) = 0 := by
      have each (σ : Equiv.Perm I) : log (exp S * w x σ) =
          S - ∑ i, log ((available A (g x) (reveal σ) i).card : ℝ) := by
        rw [log_mul (exp_pos _).ne' (prod_pos fun i _ => hp σ i).ne',
          log_exp, log_prod _ _ (fun i _ => (hp σ i).ne')]
        simp only [log_inv, sum_neg_distrib, sub_eq_add_neg]
      simp only [each, sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul]
      rw [sum_comm]
      simp only [log_available A (g x) _ (ok x _), S, mul_sum, sub_self]
    have h := sum_le_sum (s := univ) (fun σ _ =>
      log_le_sub_one_of_pos (show 0 < exp S * w x σ from
        mul_pos (exp_pos _) (prod_pos fun i _ => hp σ i)))
    rw [hlog, sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul, mul_one] at h
    exact sub_nonneg.mp h
  have hn : 0 < N := Nat.cast_pos.mpr Fintype.card_pos
  refine le_of_mul_le_mul_right ?_ hn
  calc
    _ = ∑ _x : X, N := by rw [sum_const, card_univ, nsmul_eq_mul]
    _ ≤ ∑ x : X, ∑ σ, exp S * w x σ := sum_le_sum fun x _ => avg x
    _ = ∑ σ, exp S * ∑ x, w x σ := by rw [sum_comm]; simp only [mul_sum]
    _ ≤ ∑ _σ : Equiv.Perm I, exp S :=
      sum_le_sum fun σ _ => mul_le_of_le_one_right (exp_pos _).le (pre σ)
    _ = _ := by rw [sum_const, card_univ, nsmul_eq_mul, mul_comm]

#print axioms prefix_bound
#print axioms rank_mean
#print axioms square

end BoardReplication
