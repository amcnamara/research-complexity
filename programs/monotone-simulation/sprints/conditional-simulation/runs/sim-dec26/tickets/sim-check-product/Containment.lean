import Loss
import Fragment

/-!
For any current rank bound R the probability of still avoiding the
up-set after n independent rounds is at most R (3/4)^n. The reserve
for lost mass depends only on R. No independence assumption about
the progress events is needed.
-/
namespace ProductCheck
open Finset
noncomputable section

variable {α ι : Type} [DecidableEq α]

theorem makeCode {A : Finset ι} {x : ι → Finset α} {R : ℕ}
    (sz : ∀ i ∈ A, (x i).card ≤ R) :
    ∃ (D : Finset α → ι → Finset α) (box : Finset α → Finset α),
      (∀ Z, (box Z).card ≤ R) ∧
      ∀ W i, i ∈ A → D W i ⊆ x i ∧ Disjoint W (D W i) ∧
        D W i ⊆ box (W ∪ D W i) ∧ ∃ j ∈ A, x j ⊆ W ∪ D W i := by
  classical
  let H := A.image x
  have pick (W : Finset α) (i : ι) (hi : i ∈ A) :
      ∃ Y ∈ H, Y \ W ⊆ x i ∧
        ∀ Z ∈ H, Z \ W ⊆ x i → (Y \ W).card ≤ (Z \ W).card := by
    let C := H.filter (fun Z => Z \ W ⊆ x i)
    have hc : x i ∈ C := mem_filter.mpr ⟨mem_image_of_mem x hi, sdiff_subset⟩
    obtain ⟨Y, hy, best⟩ := exists_min_image C (fun Z => (Z \ W).card) ⟨_, hc⟩
    obtain ⟨hm, hs⟩ := mem_filter.mp hy
    exact ⟨Y, hm, hs, fun Z hZ sub => best Z (mem_filter.mpr ⟨hZ, sub⟩)⟩
  have fixOne (Z : Finset α) : ∃ Y : Finset α, Y.card ≤ R ∧
      ((∃ S ∈ H, S ⊆ Z) → Y ∈ H ∧ Y ⊆ Z) := by
    by_cases h : ∃ S ∈ H, S ⊆ Z
    · obtain ⟨S, hs, inside⟩ := h
      obtain ⟨i, hi, rfl⟩ := mem_image.mp hs
      exact ⟨_, sz i hi, fun _ => ⟨hs, inside⟩⟩
    · exact ⟨∅, by simp, fun hh => False.elim (h hh)⟩
  choose! Y hY sub least using pick
  choose box cap hits using fixOne
  refine ⟨fun W i => Y W i \ W, box, cap, fun W i hi => ?_⟩
  have inside : Y W i ⊆ W ∪ (Y W i \ W) := by
    intro a ha
    by_cases hw : a ∈ W
    · exact mem_union_left _ hw
    · exact mem_union_right _ (mem_sdiff.mpr ⟨ha, hw⟩)
  obtain ⟨mem, inc⟩ := hits _ ⟨_, hY W i hi, inside⟩
  have apart : Disjoint W (Y W i \ W) :=
    disjoint_left.mpr fun _ hw hd => (mem_sdiff.mp hd).2 hw
  have loc := RandomMask.decode H _ _ _ _ (sub W i hi) apart (least W i hi) mem inc
  obtain ⟨j, hj, eq⟩ := mem_image.mp (hY W i hi)
  exact ⟨sub W i hi, apart, loc.1, j, hj, eq ▸ inside⟩

def reserve (R : ℕ) : ℝ := 2/3 * (1 - (1/4:ℝ)^R)

theorem reserve_step (R : ℕ) (pos : 0 < R) :
    reserve (R/2) + 2 * (1/4:ℝ)^R ≤ reserve R := by
  obtain ⟨t, rfl⟩ := Nat.exists_eq_succ_of_ne_zero pos.ne'
  have h := pow_le_pow_of_le_one (show (0:ℝ) ≤ 1/4 by norm_num)
    (by norm_num) (show (t+1)/2 ≤ t by omega)
  unfold reserve
  rw [pow_succ]
  linarith

variable [Fintype α]

def miss (b : ℝ) (bad : Finset α → Prop) [DecidablePred bad] : ℕ → Finset α → ℝ
  | 0, V => if bad V then 0 else 1
  | n+1, V => ∑ W, prob b W * miss b bad n (V ∪ W)

theorem hit {b : ℝ} {bad : Finset α → Prop} [DecidablePred bad]
    (up : Monotone bad) (n : ℕ) (V : Finset α) (already : bad V) :
    miss b bad n V = 0 := by
  induction n generalizing V with
  | zero => simp [miss, already]
  | succ n ih =>
    rw [miss]
    exact sum_eq_zero fun W _ => by rw [ih _ (up subset_union_left already), mul_zero]

omit [DecidableEq α] in
/-- A low-loss draw halves the rank, a high-loss draw can be ignored. -/
theorem contract {b c M : ℝ} (hb : 0 ≤ b) (h1 : b ≤ 1)
    (hc : 0 < c) (hM : 0 ≤ M)
    (lossAt next : Finset α → ℝ)
    (hl : ∀ W, 0 ≤ lossAt W)
    (mean : ∑ W, prob b W * lossAt W ≤ c)
    (accept : ∀ W, lossAt W ≤ 2*c → next W ≤ M/2)
    (skip : ∀ W, next W ≤ M) :
    ∑ W, prob b W * next W ≤ 3/4 * M := by
  have affine (W) : (4*c) * next W ≤ (2*c + lossAt W) * M := by
    by_cases low : lossAt W ≤ 2*c
    · nlinarith [mul_le_mul_of_nonneg_left (accept W low) hc.le,
        mul_nonneg (hl W) hM]
    · nlinarith [mul_le_mul_of_nonneg_left (skip W) hc.le,
        mul_le_mul_of_nonneg_right (le_of_not_ge low) hM]
  apply le_of_mul_le_mul_left _ (show 0 < 4*c by positivity)
  calc
    _ = ∑ W, prob b W * (4*c * next W) := by
      rw [mul_sum]
      exact sum_congr rfl fun _ _ => by ring
    _ ≤ ∑ W, prob b W * ((2*c + lossAt W) * M) :=
      sum_le_sum fun W _ => mul_le_mul_of_nonneg_left (affine W) (nonneg hb h1 W)
    _ = (2*c + ∑ W, prob b W * lossAt W) * M := by
      simp_rw [← mul_assoc, mul_add]
      rw [← sum_mul, sum_add_distrib, ← sum_mul, total, one_mul]
    _ ≤ _ := by nlinarith [mul_le_mul_of_nonneg_right mean hM]

theorem rounds {b k : ℝ} (hb : 0 ≤ b) (h1 : b ≤ 1) (hk : 0 ≤ k) (rate : b*k = 64)
    {bad : Finset α → Prop} [DecidablePred bad] (up : Monotone bad)
    (m : ι → ℝ) (n R : ℕ) (A : Finset ι) (x : ι → Finset α) (V : Finset α)
    (hm : ∀ i, 0 ≤ m i)
    (spread : ∀ J : Finset α, k^J.card * (∑ i ∈ A, if J ⊆ x i then m i else 0) ≤ 1)
    (sz : ∀ i ∈ A, (x i).card ≤ R)
    (guarantee : ∀ i ∈ A, bad (V ∪ x i))
    (mass : reserve R < ∑ i ∈ A, m i) :
    miss b bad n V ≤ R * (3/4:ℝ)^n := by
  have zeroCase (A : Finset ι) (x : ι → Finset α) (V : Finset α)
      (h : ∀ i ∈ A, (x i).card ≤ 0)
      (hb' : ∀ i ∈ A, bad (V ∪ x i))
      (hn : reserve 0 < ∑ i ∈ A, m i) : bad V := by
    have ha : A.Nonempty := by
      by_contra! he
      simp [not_nonempty_iff_eq_empty.mp he, reserve] at hn
    obtain ⟨i, hi⟩ := ha
    have empty := card_eq_zero.mp (Nat.eq_zero_of_le_zero (h i hi))
    simpa only [empty, union_empty] using hb' i hi
  induction n generalizing R A x V with
  | zero =>
    by_cases hR : R = 0
    · subst R
      rw [hit up _ _ (zeroCase A x V sz guarantee mass)]
      simp
    have one : (1:ℝ) ≤ R := by exact_mod_cast (show 1 ≤ R by omega)
    rw [miss, pow_zero, mul_one]
    split <;> linarith
  | succ n ih =>
    by_cases hR : R = 0
    · subst R
      rw [hit up _ _ (zeroCase A x V sz guarantee mass)]
      simp
    obtain ⟨D, box, cap, code⟩ := makeCode sz
    let dropped (W : Finset α) := ∑ i ∈ A, if R < 2*(D W i).card then m i else 0
    have bound : ∑ W, prob b W * dropped W ≤ (1/4:ℝ)^R :=
      loss A x m D box R hb h1 hk rate (fun i _ => hm i) spread cap fun W i hi =>
        ⟨(code W i hi).1, (code W i hi).2.1, (code W i hi).2.2.1⟩
    have nn (W) : 0 ≤ dropped W := by
      refine sum_nonneg fun i hi => ?_
      split
      · exact hm i
      · exact le_rfl
    rw [miss, pow_succ, ← mul_assoc, mul_comm _ (3/4:ℝ)]
    apply contract hb h1 (by positivity) (by positivity) dropped _ nn bound
    · intro W low
      let keep := A.filter (fun i => ¬ R < 2*(D W i).card)
      have sub : keep ⊆ A := filter_subset _ _
      have retained : reserve (R/2) < ∑ i ∈ keep, m i := by
        have splitMass : dropped W + ∑ i ∈ keep, m i = ∑ i ∈ A, m i := by
          unfold dropped keep
          rw [← sum_filter, sum_filter_add_sum_filter_not]
        linarith [reserve_step R (by omega)]
      have newSpread (J : Finset α) :
          k^J.card * (∑ i ∈ keep, if J ⊆ D W i then m i else 0) ≤ 1 := by
        have thin := RandomMask.thinning A keep m x (D W) hm
          sub (fun i hi => (code W i (sub hi)).1) J
        specialize spread J
        conv_lhs at thin => rw [sum_filter]
        conv_rhs at thin => rw [sum_filter]
        exact le_trans (mul_le_mul_of_nonneg_left thin (pow_nonneg hk _)) spread
      have newSize : ∀ i ∈ keep, (D W i).card ≤ R/2 := by
        intro i hi
        have := (mem_filter.mp hi).2
        omega
      have newGood : ∀ i ∈ keep, bad (V ∪ W ∪ D W i) := by
        intro i hi
        obtain ⟨j, hj, sub'⟩ := (code W i (sub hi)).2.2.2
        rw [union_assoc]
        exact up (union_subset_union (Subset.refl _) sub') (guarantee j hj)
      apply (ih (R/2) keep (D W) (V ∪ W) newSpread
        newSize newGood retained).trans
      have floorHalf : ((R/2 : ℕ) : ℝ) * 2 ≤ R := by
        exact_mod_cast (show R/2*2 ≤ R by omega)
      nlinarith [mul_le_mul_of_nonneg_right floorHalf (show (0:ℝ) ≤ (3/4)^n by positivity)]
    · intro W
      exact ih R A x (V ∪ W) spread sz
        (fun i hi => up (union_subset_union subset_union_left (Subset.refl _)) (guarantee i hi)) mass

#print axioms makeCode
#print axioms reserve_step
#print axioms contract
#print axioms rounds

end
end ProductCheck
