import Failure
import Simultaneous
import Mathlib.Data.Fintype.BigOperators

/-! Preimages of fixed color sets and the union bound over a whole map. -/
namespace ProductCheck
open Finset
noncomputable section

variable {α : Type} [Fintype α] [DecidableEq α] {B g t : ℕ}

def block (c : α → Fin B) (J : Finset (Fin B)) := univ.filter fun x => c x ∈ J

theorem fixedLaw (hB : 0 < B) (J : Finset (Fin B)) (f : Finset α → ℝ) :
    (∑ c : α → Fin B, (1 / (Fintype.card (α → Fin B) : ℝ)) * f (block c J)) =
      ∑ S, prob ((J.card:ℝ)/B) S * f S := by
  apply identify _ (fun c : α → Fin B => block c J)
  intro S
  have hp : (0:ℝ) < B := by exact_mod_cast hB
  let h := fun (x : α) (j : Fin B) => (if j ∈ J → x ∈ S then (1:ℝ) else 0) * (1/B)
  have per (c : α → Fin B) :
      (if block c J ⊆ S then (1:ℝ) / Fintype.card (α → Fin B) else 0) =
      ∏ x, h x (c x) := by
    have sub : block c J ⊆ S ↔ ∀ x ∈ (univ : Finset α), c x ∈ J → x ∈ S := by
      simp [Finset.subset_iff, block]
    unfold h
    simp only [prod_mul_distrib, prod_boole, sub, prod_const, card_univ, Fintype.card_fun,
      Fintype.card_fin, Nat.cast_pow, div_pow, one_pow]
    split <;> simp
  have each (x : α) : ∑ j, h x j = if x ∈ S then 1 else 1 - (J.card:ℝ)/B := by
    unfold h
    rw [← sum_mul]
    by_cases hx : x ∈ S
    · simp [hx, hp.ne']
    · rw [if_neg hx]
      simp only [hx, imp_false]
      rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one]
      have e : univ.filter (fun j => j ∉ J) = Jᶜ := by ext; simp
      rw [e, card_compl, Fintype.card_fin, Nat.cast_sub (by simpa using card_le_univ J)]
      field_simp
  simp_rw [per]
  rw [← Fintype.prod_sum h]
  simp_rw [each]
  rw [← prod_mul_prod_compl S]
  have one : ∏ x ∈ S, (if x ∈ S then (1:ℝ) else 1 - (J.card:ℝ)/B) = 1 :=
    prod_eq_one fun _ hx => if_pos hx
  rw [one, one_mul]
  have other : ∏ x ∈ Sᶜ, (if x ∈ S then (1:ℝ) else 1 - (J.card:ℝ)/B) =
      ∏ _x ∈ Sᶜ, (1 - (J.card:ℝ)/B) :=
    prod_congr rfl fun _ hx => if_neg (mem_compl.mp hx)
  rw [other, prod_const, card_compl]

def palette (k : ℝ) (g t : ℕ) :=
  ⌈(g:ℝ) * k * (2 * Real.exp 1 * k)^((g:ℝ) / t)⌉₊

theorem price {k : ℝ} (hk : 1 < k) (hg : 0 < g) (ht : 0 < t) (B : ℕ)
    (hB : B = palette k g t) :
    g ≤ B ∧ (2 * Real.exp 1 * k)^g * (k * ((g:ℝ) / B))^t ≤ 1 := by
  let z := 2 * Real.exp 1 * k
  let y := z^((g:ℝ) / t)
  have le : (g:ℝ) * k * y ≤ B := by rw [hB]; exact Nat.le_ceil _
  have he : 1 ≤ Real.exp 1 := by linarith [Real.add_one_le_exp 1]
  have hz : 1 ≤ z := by unfold z; nlinarith
  have hy : 1 ≤ y := Real.one_le_rpow hz (by positivity)
  have ge : (g:ℝ) ≤ B := le_trans
    (le_trans (le_mul_of_one_le_right (by positivity) hk.le)
      (le_mul_of_one_le_right (mul_nonneg (by positivity) (by linarith : 0 ≤ k)) hy)) le
  have large : g ≤ B := by exact_mod_cast ge
  have hb : (0:ℝ) < B := by exact_mod_cast (lt_of_lt_of_le hg large)
  have ht' : (0:ℝ) < t := by exact_mod_cast ht
  have hk' : 0 < k := by linarith
  have root : y^t = z^g := by
    unfold y
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by linarith : 0 ≤ z),
      div_mul_cancel₀ _ ht'.ne', Real.rpow_natCast]
  refine ⟨large, ?_⟩
  change z^g * _ ≤ _
  rw [← root, ← mul_pow]
  apply pow_le_one₀ (mul_nonneg (by linarith : 0 ≤ y) (by positivity))
  rw [← mul_div_assoc, ← mul_div_assoc, div_le_iff₀ hb, one_mul]
  linarith

theorem count (hB : 0 < B) (g : ℕ) :
    (((univ : Finset (Fin B)).powersetCard g).card:ℝ) * ((g:ℝ)/B)^g ≤ Real.exp 1 ^ g := by
  let z := (g:ℝ)/B
  have hn : 0 ≤ z := by unfold z; positivity
  calc
    _ = ∑ J ∈ (univ : Finset (Fin B)).powersetCard g, ∏ _i ∈ J, z := by
      rw [← nsmul_eq_mul, ← sum_const]
      apply sum_congr rfl
      intro J hj
      rw [prod_const, (mem_powersetCard.mp hj).2]
    _ ≤ ∑ J ∈ (univ : Finset (Fin B)).powerset, ∏ _i ∈ J, z :=
      sum_le_sum_of_subset_of_nonneg (fun _ h => mem_powerset.mpr (mem_powersetCard.mp h).1)
        (fun _ _ _ => prod_nonneg fun _ _ => hn)
    _ = (z + 1)^B := by
      rw [← prod_add_one (f := fun _ : Fin B => z), prod_const, card_univ, Fintype.card_fin]
    _ ≤ Real.exp z ^ B := pow_le_pow_left₀ (by positivity) (Real.add_one_le_exp _) B
    _ = _ := by
      have hb : (0:ℝ) < B := by exact_mod_cast hB
      rw [← Real.exp_nat_mul, ← Real.exp_nat_mul]
      unfold z
      rw [mul_div_cancel₀ _ hb.ne', mul_one]

open scoped Classical in
def fails (F : Finset α → ℝ) (δ : ℝ) (g B : ℕ) : Finset (α → Fin B) :=
  univ.filter (fun c => ∃ J : Finset (Fin B), J.card ≤ g ∧ F (block c J) < δ/2)

theorem paletteFit {a δ : ℝ} (ha : 0 < a) (ha1 : a ≤ 1) (hd : 0 < δ) (hd1 : δ ≤ 1)
    (hg : 0 < g) (ht : 0 < t) (r B : ℕ) (eq : B = palette (scale r a δ) g t) :
    g ≤ B ∧ (2 * Real.exp 1 * scale r a δ)^g * (scale r a δ * ((g:ℝ) / B))^t ≤ 1 :=
  price (kappaLarge ha ha1 (le_trans (bitsPos hd hd1) (Nat.le_add_left _ _))) hg ht B eq

theorem mapBound (F : Finset α → ℝ) (decr : Antitone F) (cap : ∀ S, F S ≤ 1)
    (a δ : ℝ) (ha : 0 < a) (ha1 : a ≤ 1) (hd : 0 < δ) (hd1 : δ ≤ 1)
    (hg : 0 < g) (ht : 0 < t) (B : ℕ)
    (eq : B = palette (scale (Fintype.card α) a δ) g t)
    (mean : ∀ I : Finset α, I.card < g+t → δ ≤ ∑ T, prob a T * F (I ∪ T)) :
    2^g * (fails F δ g B).card ≤ Fintype.card (α → Fin B) := by
  classical
  let k := scale (Fintype.card α) a δ
  let z := (g:ℝ)/B
  have hk : 0 ≤ k := by unfold k scale kappa; positivity
  obtain ⟨gb, budget⟩ := paletteFit ha ha1 hd hd1 hg ht _ B eq
  have hB := hg.trans_le gb
  have hb : (0:ℝ) < B := by exact_mod_cast hB
  have hz : 0 ≤ z := by unfold z; positivity
  have hz1 : z ≤ 1 := (div_le_iff₀ hb).mpr (by rw [one_mul]; exact_mod_cast gb)
  let N := Fintype.card (α → Fin B)
  have hN : (0:ℝ) < N := by
    unfold N
    rw [Fintype.card_fun, Fintype.card_fin, Nat.cast_pow]
    positivity
  let C := (univ : Finset (Fin B)).powersetCard g
  let E (J : Finset (Fin B)) :=
    univ.filter (fun c : α → Fin B => F (block c J) < δ/2)
  have incl : fails F δ g B ⊆ C.biUnion E := by
    intro c hc
    obtain ⟨J, hj, bad⟩ := (mem_filter.mp hc).2
    obtain ⟨K, sub, hu, hK⟩ := exists_subsuperset_card_eq (subset_univ J) hj (by simpa)
    have more : block c J ⊆ block c K :=
      fun _ hx => mem_filter.mpr ⟨mem_univ _, sub (mem_filter.mp hx).2⟩
    exact mem_biUnion.mpr ⟨K, mem_powersetCard.mpr ⟨hu, hK⟩,
      mem_filter.mpr ⟨mem_univ _, lt_of_le_of_lt (decr more) bad⟩⟩
  have fixed (J) (hj : J ∈ C) :
      ((E J).card:ℝ) * (1 / N) ≤ (k*z)^(g+t) := by
    have h := fixedLaw (α := α) hB J (fun X => if F X < δ/2 then 1 else 0)
    rw [(mem_powersetCard.mp hj).2] at h
    simp only [mul_ite, mul_one, mul_zero] at h
    apply le_trans _ (productBound F decr cap a δ z ha ha1 hd hd1 hz hz1 (g+t) mean)
    apply le_of_eq
    rw [← h, ← sum_filter, sum_const, nsmul_eq_mul]
  have unionBound :
      ((fails F δ g B).card:ℝ) * (1 / N) ≤ (C.card:ℝ) * (k*z)^(g+t) := by
    have lim : ((fails F δ g B).card:ℝ) ≤ ∑ J ∈ C, ((E J).card:ℝ) := by
      exact_mod_cast (card_le_card incl).trans card_biUnion_le
    apply (mul_le_mul_of_nonneg_right lim (by positivity : 0 ≤ (1:ℝ)/N)).trans
    rw [sum_mul]
    apply (sum_le_sum fixed).trans
    rw [sum_const, nsmul_eq_mul]
  have final := (mul_le_mul_of_nonneg_left unionBound
    (by positivity : (0:ℝ) ≤ 2^g)).trans (RandomMask.cancel g t C.card k z (Real.exp 1)
      hk hz (count hB g) budget)
  rw [← mul_assoc, ← mul_div_assoc, mul_one, div_le_iff₀ hN, one_mul] at final
  exact_mod_cast final

/-- The list is fixed before the choice of function. No single list
entry is required to work for all the functions. -/
theorem common {ι : Type} [Fintype ι] (F : ι → Finset α → ℝ)
    (cnt : Fintype.card ι ≤ 2^Fintype.card α)
    (decr : ∀ i, Antitone (F i)) (cap : ∀ i S, F i S ≤ 1)
    (a δ : ℝ) (ha : 0 < a) (ha1 : a ≤ 1) (hd : 0 < δ) (hd1 : δ ≤ 1)
    (hg : 0 < g) (ht : 0 < t) (B : ℕ)
    (eq : B = palette (scale (Fintype.card α) a δ) g t)
    (mean : ∀ i (I : Finset α), I.card < g+t → δ ≤ ∑ T, prob a T * F i (I ∪ T)) :
    ∃ maps : Fin (Fintype.card α + 1) → α → Fin B,
      ∀ i, ∃ l, ∀ J : Finset (Fin B), J.card ≤ g → δ/2 ≤ F i (block (maps l) J) := by
  classical
  let r := Fintype.card α
  let N := Fintype.card (α → Fin B)
  have hB : 0 < B := hg.trans_le (paletteFit ha ha1 hd hd1 hg ht _ B eq).1
  have pos : 0 < N := by
    unfold N
    rw [Fintype.card_fun, Fintype.card_fin]
    exact pow_pos hB _
  let reject (i : ι) := Fintype.piFinset (fun _ : Fin (r+1) => fails (F i) δ g B)
  have small (i : ι) : 2^(r+1) * (reject i).card ≤ N^(r+1) := by
    have le : 2 * (fails (F i) δ g B).card ≤ N :=
      le_trans (Nat.mul_le_mul_right _ (show 2 ≤ 2^g by
        simpa using pow_le_pow_right₀ (show (1:ℕ) ≤ 2 by decide) hg))
        (mapBound _ (decr i) (cap i) a δ ha ha1 hd hd1 hg ht B eq (mean i))
    unfold reject
    rw [Fintype.card_piFinset, prod_const, card_univ, Fintype.card_fin, ← mul_pow]
    exact Nat.pow_le_pow_left le _
  have few : (univ.biUnion reject).card <
      (univ : Finset (Fin (r+1) → α → Fin B)).card := by
    rw [card_univ, Fintype.card_fun, Fintype.card_fin]
    apply lt_of_mul_lt_mul_left _ (by positivity : (0:ℕ) ≤ 2^(r+1))
    calc
      _ ≤ 2^(r+1) * ∑ i, (reject i).card := Nat.mul_le_mul_left _ card_biUnion_le
      _ ≤ ∑ _i : ι, N^(r+1) := by rw [mul_sum]; exact sum_le_sum (fun i _ => small i)
      _ < 2^(r+1) * N^(r+1) := by
        rw [sum_const, card_univ, smul_eq_mul]
        have strict : Fintype.card ι < 2^(r+1) :=
          lt_of_le_of_lt cnt (by
            change (2:ℕ)^r < 2^(r+1)
            rw [pow_succ]
            have : 0 < 2^r := by positivity
            omega)
        exact Nat.mul_lt_mul_of_pos_right strict (pow_pos pos _)
  obtain ⟨maps, _, ok⟩ := exists_mem_not_mem_of_card_lt_card few
  refine ⟨maps, fun i => ?_⟩
  apply Classical.byContradiction
  intro missing
  push_neg at missing
  apply ok
  refine mem_biUnion.mpr ⟨i, mem_univ _, Fintype.mem_piFinset.mpr fun l => ?_⟩
  exact mem_filter.mpr ⟨mem_univ _, missing l⟩

#print axioms common
#print axioms fixedLaw
#print axioms price
#print axioms count
#print axioms mapBound
end
end ProductCheck
