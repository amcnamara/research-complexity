import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A finite weighted estimate for the placement step. The hit sets need
not have independent membership events. -/

namespace FixedComparisons

open Finset

variable {I V : Type*} [DecidableEq V]

private theorem subset_sum (P S : Finset V) (h : S ⊆ P) (x : ℝ) :
    (1+x)^S.card = ∑ A ∈ P.powerset, if A ⊆ S then x^A.card else 0 := by
  have he : P.powerset.filter (· ⊆ S) = S.powerset := by
    ext A
    simp only [mem_filter, mem_powerset]
    exact ⟨And.right, fun ha => ⟨ha.trans h, ha⟩⟩
  rw [← sum_filter, he]
  simpa [add_comm] using (sum_pow_mul_eq_add_pow x 1 S).symm

/-- Control an exponential moment by upper bounds on joint inclusions. -/
theorem moment (Ω : Finset I) (P : Finset V) (hit : I → Finset V) (w : I → ℝ)
    {ρ : ℝ} (sub : ∀ i ∈ Ω, hit i ⊆ P)
    (joint : ∀ A ⊆ P, ∑ i ∈ Ω with A ⊆ hit i, w i ≤ ρ^A.card)
    (x : ℝ) (hx : 0 ≤ x) :
    ∑ i ∈ Ω, w i * (1+x)^(hit i).card ≤ (1 + x*ρ)^P.card := by
  calc
    _ = ∑ i ∈ Ω, ∑ A ∈ P.powerset, if A ⊆ hit i then w i * x^A.card else 0 := by
      refine sum_congr rfl ?_
      intro i hi
      rw [subset_sum P _ (sub i hi), mul_sum]
      simp [mul_ite]
    _ ≤ ∑ A ∈ P.powerset, (x*ρ)^A.card := by
      rw [sum_comm]
      refine sum_le_sum ?_
      intro A hA
      rw [← sum_filter, ← sum_mul, mul_pow, mul_comm (x ^ A.card)]
      exact mul_le_mul_of_nonneg_right (joint A (mem_powerset.mp hA)) (pow_nonneg hx _)
    _ = _ := by simpa [add_comm] using sum_pow_mul_eq_add_pow (x*ρ) 1 P

private theorem choose_ratio {m n k : ℕ} (hm : m ≤ n) (hk : k ≤ m) :
    (n-k).choose (m-k) * n^k ≤ n.choose m * m^k := by
  have fd : m.descFactorial k * n^k ≤ n.descFactorial k * m^k := by
    induction k with
    | zero => simp
    | succ k ih =>
      have ht : k ≤ m := Nat.le_of_succ_le hk
      have one : (m-k)*n ≤ (n-k)*m := by
        rw [Nat.sub_mul, Nat.sub_mul, Nat.mul_comm m n]
        exact Nat.sub_le_sub_left (Nat.mul_le_mul_left k hm) _
      rw [Nat.descFactorial_succ, Nat.descFactorial_succ, pow_succ', pow_succ',
        mul_mul_mul_comm, mul_mul_mul_comm (n-k)]
      exact Nat.mul_le_mul one (ih ht)
  rw [Nat.descFactorial_eq_factorial_mul_choose, Nat.descFactorial_eq_factorial_mul_choose,
    mul_assoc, mul_assoc] at fd
  have hc := Nat.le_of_mul_le_mul_left fd (Nat.factorial_pos k)
  apply Nat.le_of_mul_le_mul_left _ (Nat.choose_pos (hk.trans hm))
  rw [← mul_assoc, ← Nat.choose_mul hm hk, mul_assoc, ← mul_assoc (n.choose k),
    mul_comm (n.choose k) (n.choose m), mul_assoc]
  exact Nat.mul_le_mul_left _ hc

/-- Upper joint probabilities under a uniform fixed-size subset. -/
theorem blockJoint (U A : Finset V) {m : ℕ} (hm : m ≤ U.card) (ha : A ⊆ U) :
    (∑ B ∈ U.powersetCard m with A ⊆ B, (U.card.choose m : ℝ)⁻¹) ≤
      (m / (U.card : ℝ)) ^ A.card := by
  by_cases hk : A.card ≤ m
  · have hc : ((U.powersetCard m).filter (A ⊆ ·)).card ≤
        (U.card - A.card).choose (m - A.card) := by
      rw [← card_sdiff ha, ← card_powersetCard]
      apply card_le_card_of_injOn (fun B => B \ A)
      · intro B h
        obtain ⟨hb, hab⟩ := mem_filter.mp h
        obtain ⟨bs, bm⟩ := mem_powersetCard.mp hb
        exact mem_powersetCard.mpr ⟨sdiff_subset_sdiff bs (Subset.refl _),
          by rw [card_sdiff hab, bm]⟩
      · intro B hb C hc he
        have ab := (mem_filter.mp hb).2
        have ac := (mem_filter.mp hc).2
        exact (sdiff_union_of_subset ab).symm.trans
          ((congrArg (· ∪ A) he).trans (sdiff_union_of_subset ac))
    by_cases hu : U.card = 0
    · have hm0 := Nat.eq_zero_of_le_zero (hm.trans_eq hu)
      have ha0 := card_eq_zero.mp (Nat.eq_zero_of_le_zero (hk.trans_eq hm0))
      simp [ha0, hm0, hu]
    rw [sum_const, nsmul_eq_mul, ← div_eq_mul_inv, div_pow,
      div_le_div_iff₀ (by exact_mod_cast (Nat.choose_pos hm)) (by positivity),
      mul_comm ((m : ℝ) ^ A.card)]
    exact_mod_cast (Nat.mul_le_mul_right (U.card^A.card) hc).trans (choose_ratio hm hk)
  · have he : (U.powersetCard m).filter (A ⊆ ·) = ∅ := by
      ext B
      simp only [mem_filter, mem_powersetCard, not_mem_empty, iff_false]
      rintro ⟨⟨_, h⟩, hab⟩
      exact hk ((card_le_card hab).trans_eq h)
    rw [he, sum_empty]
    positivity


/-- There are q disjoint pairs. The internal signed sum vanishes when
fewer than a endpoints are hit. On a fixed block, all but at most the
number of hits still constrain the tail. The outer average is over blocks. -/
theorem matchingBound (Ω : Finset I) (P : Finset V) (hit : I → Finset V) (w f : I → ℝ)
    {ρ K β : ℝ} {q a : ℕ} (hcard : P.card = 2*q)
    (sub : ∀ i ∈ Ω, hit i ⊆ P) (hw : ∀ i ∈ Ω, 0 ≤ w i)
    (joint : ∀ A ⊆ P, ∑ i ∈ Ω with A ⊆ hit i, w i ≤ ρ^A.card)
    (hβ : 1 ≤ β) (balance : β * (8*ρ) = 1) (hK : 0 ≤ K)
    (small : ∀ i ∈ Ω, (hit i).card < a → f i = 0)
    (tail : ∀ i ∈ Ω, 2^q * |f i| ≤ K * 2^(hit i).card) :
    |∑ i ∈ Ω, w i * f i| ≤ K * (8*ρ)^a * (25/32)^q := by
  have hb : 0 < β := lt_of_lt_of_le zero_lt_one hβ
  have hloc (i : I) (hi : i ∈ Ω) :
      (β^a * 2^q) * |f i| ≤ K * (1+2*β)^(hit i).card := by
    by_cases he : (hit i).card < a
    · rw [small i hi he, abs_zero, mul_zero]
      positivity
    · calc
        _ = β^a * (2^q * |f i|) := mul_assoc _ _ _
        _ ≤ β^(hit i).card * (K * 2^(hit i).card) :=
          mul_le_mul (pow_le_pow_right₀ hβ (le_of_not_gt he)) (tail i hi)
            (by positivity) (by positivity)
        _ = K * (2*β)^(hit i).card := by rw [mul_pow]; ring
        _ ≤ _ := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity)
          (by linarith) _) hK
  apply le_of_mul_le_mul_left _ (show 0 < β^a * 2^q by positivity)
  calc
    _ ≤ (β^a * 2^q) * ∑ i ∈ Ω, |w i * f i| :=
      mul_le_mul_of_nonneg_left (abs_sum_le_sum_abs _ _) (by positivity)
    _ ≤ K * ∑ i ∈ Ω, w i * (1+2*β)^(hit i).card := by
      rw [mul_sum, mul_sum]
      refine sum_le_sum ?_
      intro i hi
      rw [abs_mul, abs_of_nonneg (hw i hi), mul_left_comm, mul_left_comm K]
      exact mul_le_mul_of_nonneg_left (hloc i hi) (hw i hi)
    _ ≤ K * (1 + 2*β*ρ)^P.card := mul_le_mul_of_nonneg_left
      (moment Ω P hit w sub joint (2*β) (by positivity)) hK
    _ = K * (25/16)^q := by
      rw [hcard, pow_mul, show (1 + 2*β*ρ)^2 = 25/16 by
        rw [show 1 + 2*β*ρ = 5/4 by linarith]
        norm_num]
    _ = _ := by
      have h1 : β^a * (8*ρ)^a = 1 := by rw [← mul_pow, balance, one_pow]
      have h2 : (2:ℝ)^q * (25/32)^q = (25/16)^q := by rw [← mul_pow]; norm_num
      rw [← h2]
      calc
        _ = K * (β^a * (8*ρ)^a) * (2^q * (25/32)^q) := by rw [h1, mul_one]
        _ = _ := by ring

/-- The bound used for uniform blocks, with only the vanishing threshold
and the estimate conditional on a block left as hypotheses on f. -/
theorem uniform (U P : Finset V) (f : Finset V → ℝ) {m q a : ℕ} {K : ℝ}
    (pU : P ⊆ U) (hcard : P.card = 2*q) (hm : 0 < m) (large : 8*m ≤ U.card)
    (hK : 0 ≤ K) (small : ∀ B ∈ U.powersetCard m, (P ∩ B).card < a → f B = 0)
    (tail : ∀ B ∈ U.powersetCard m, 2^q * |f B| ≤ K * 2^(P ∩ B).card) :
    |∑ B ∈ U.powersetCard m, (U.card.choose m : ℝ)⁻¹ * f B| ≤
      K * (8*((m : ℝ)/U.card))^a * (25/32)^q := by
  have hu : 0 < (U.card : ℝ) := by exact_mod_cast lt_of_lt_of_le (by positivity) large
  have hp : 0 < 8*((m : ℝ)/U.card) := by positivity
  have hs : 8*((m : ℝ)/U.card) ≤ 1 := by
    rw [← mul_div_assoc, div_le_iff₀ hu, one_mul]
    exact_mod_cast large
  apply matchingBound _ P (fun B => P ∩ B) (fun _ => (U.card.choose m : ℝ)⁻¹) f hcard
    (fun _ _ => inter_subset_left) (fun _ _ => by positivity) _
    ((one_le_inv₀ hp).mpr hs) (inv_mul_cancel₀ hp.ne') hK small tail
  intro A hA
  have he (B : Finset V) : A ⊆ P ∩ B ↔ A ⊆ B :=
    ⟨fun h => h.trans inter_subset_right, fun h => subset_inter hA h⟩
  simp_rw [he]
  exact blockJoint U A (by omega) (hA.trans pU)

#print axioms blockJoint
#print axioms moment
#print axioms matchingBound
#print axioms uniform

end FixedComparisons
