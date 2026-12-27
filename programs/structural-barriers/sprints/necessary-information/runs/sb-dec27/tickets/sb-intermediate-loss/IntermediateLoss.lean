import OneMiss

/-! Finite converse for a growing number of errors.
U indexes rows, slots and table positions. For a fixed slot set J,
degree counts the actual multiplicity of each row in J. -/

namespace IntermediateLoss
open Finset BatchError Real
noncomputable section

variable {U W A T R : Type*}

section Rows
variable [Fintype U] [DecidableEq U] (S : U → Finset U) (k : ℕ) (M : ℝ)

/-- Every k rows miss at most M slots. -/
def misses :=
  ∀ P : Finset U, P.card = k → (∑ j, bit (Disjoint (S j) P)) ≤ M

def degree (J : Finset U) (u : U) := ∑ j ∈ J, bit (u ∈ S j)

def rare (J : Finset U) : Finset U :=
  univ.filter fun u => M + k * degree S J u < J.card

/-- A slot of J either misses P or contributes at least one incidence. -/
lemma cover (miss : misses S k M) (J P : Finset U) (hp : P.card = k) :
    (J.card : ℝ) ≤ M + ∑ u ∈ P, degree S J u := by
  have per (j : U) (_ : j ∈ J) :
      (1 : ℝ) ≤ bit (Disjoint (S j) P) + ∑ u ∈ P, bit (u ∈ S j) := by
    by_cases e : Disjoint (S j) P
    · rw [bit_pos e]
      exact le_add_of_nonneg_right (sum_nonneg fun _ _ => bit_nn _)
    · rw [bit_neg e, zero_add]
      obtain ⟨u, hu, hv⟩ := not_disjoint_iff.mp e
      rw [← bit_pos hu]
      exact single_le_sum (f := fun u => bit (u ∈ S j)) (fun _ _ => bit_nn _) hv
  have h := sum_le_sum per
  rw [sum_const, nsmul_eq_mul, mul_one, sum_add_distrib, sum_comm (s := J) (t := P)] at h
  have partialSum : (∑ j ∈ J, bit (Disjoint (S j) P)) ≤ M :=
    (sum_le_univ_sum_of_nonneg (fun _ => bit_nn _)).trans (miss P hp)
  exact h.trans (add_le_add partialSum le_rfl)

/-- Equation (5). The same exceptional row set works for all words
with the specified set J of disputes for this index. -/
theorem rare_lt (hk : 0 < k) (miss : misses S k M) (J : Finset U) :
    (rare S k M J).card < k := by
  by_contra! h
  obtain ⟨P, hP, hp⟩ := exists_subset_card_eq h
  have nonempty : P.Nonempty := card_pos.mp (hp.symm ▸ hk)
  have each (u : U) (hu : u ∈ P) :
      M + k * degree S J u < J.card := (mem_filter.mp (hP hu)).2
  have small := sum_lt_sum_of_nonempty nonempty each
  rw [sum_add_distrib, ← mul_sum, sum_const, sum_const, nsmul_eq_mul,
    nsmul_eq_mul, hp, ← mul_add] at small
  exact (not_lt_of_ge (cover S k M miss J P hp))
    (lt_of_mul_lt_mul_left small (Nat.cast_nonneg k))

def demands (D : U → Finset U) (G : Finset U) (i : U) :=
  G.filter fun j => i ∈ D j

omit [Fintype U] [DecidableEq U] in
lemma degree_nn (J : Finset U) (u : U) : 0 ≤ degree S J u :=
  sum_nonneg fun _ _ => bit_nn _

lemma by_index (D : U → Finset U) (G : Finset U) (f : U → U → ℝ) :
    (∑ i, ∑ j ∈ demands D G i, f j i) = ∑ j ∈ G, ∑ i ∈ D j, f j i := by
  simp only [demands, sum_filter]
  rw [sum_comm]
  exact sum_congr rfl fun j _ => by rw [← sum_filter]; simp

omit [DecidableEq U] in
lemma bit_count (P : Finset U) : (∑ i, bit (i ∈ P)) = (P.card : ℝ) := by
  classical
  calc
    _ = ∑ i, if i ∈ P then (1 : ℝ) else 0 :=
      sum_congr rfl fun i _ => by by_cases h : i ∈ P <;> simp [bit, h]
    _ = _ := by rw [← sum_filter]; simp

def marked (D : U → Finset U) (G : Finset U) (row : U → U) :=
  univ.filter fun i => row i ∈ rare S k M (demands D G i)

/-- Equations (4) and (6). Retain the entire set D j of disputed indices. -/
theorem charge (hM : 0 ≤ M) (D : U → Finset U) (G : Finset U) (row : U → U)
    (b L : ℝ) (large : ∀ j ∈ G, L ≤ (D j).card)
    (hits : ∀ j ∈ G, (∑ i ∈ D j, bit (row i ∈ S j)) ≤ 2*b) :
    (L - 2*b*k) * G.card ≤ Fintype.card U * M +
      (Fintype.card U : ℝ) * (marked S k M D G row).card := by
  have size : (∑ i, ((demands D G i).card : ℝ)) = ∑ j ∈ G, ((D j).card : ℝ) := by
    simpa using by_index D G (fun _ _ => 1)
  have lo := sum_le_sum large
  rw [sum_const, nsmul_eq_mul, ← size] at lo
  have use := sum_le_sum hits
  rw [sum_const, nsmul_eq_mul, ← by_index D G (fun j i => bit (row i ∈ S j))] at use
  have per (i : U) (_ : i ∈ univ) :
      ((demands D G i).card : ℝ) ≤ M + k * degree S (demands D G i) (row i) +
        Fintype.card U * bit (i ∈ marked S k M D G row) := by
    by_cases e : i ∈ marked S k M D G row
    · rw [bit_pos e, mul_one]
      exact (show ((demands D G i).card : ℝ) ≤ Fintype.card U by
        exact_mod_cast card_le_univ _).trans
        (le_add_of_nonneg_left (add_nonneg hM (mul_nonneg (Nat.cast_nonneg _) (degree_nn _ _ _))))
    · rw [bit_neg e, mul_zero, add_zero]
      exact le_of_not_gt fun h => e (mem_filter.mpr ⟨mem_univ _,
        mem_filter.mpr ⟨mem_univ _, h⟩⟩)
  have up := lo.trans (sum_le_sum per)
  have cnt : (∑ i, bit (i ∈ marked S k M D G row)) =
      ((marked S k M D G row).card : ℝ) := bit_count _
  rw [sum_add_distrib, sum_add_distrib, sum_const, card_univ, nsmul_eq_mul,
    ← mul_sum, ← mul_sum, cnt] at up
  unfold degree at up
  linarith only [up, mul_le_mul_of_nonneg_left use (Nat.cast_nonneg (α := ℝ) k)]

end Rows

section Volume
variable [Fintype U] [Nonempty U] [DecidableEq U]

/-- Within a class with fixed marks, each marked index contributes
at least log(h/k) to the support deficit. -/
lemma marked_volume (pos : W → U → U) (inj : Function.Injective pos)
    (k : ℕ) (hk : 0 < k) (F : Finset W) (hf : F.Nonempty) (I : Finset U)
    (small : ∀ i ∈ I, (support pos F i).card ≤ k) :
    I.card * log ((Fintype.card U : ℝ) / k) ≤
      log ((Fintype.card U : ℝ)^Fintype.card U / F.card) := by
  have hp : 0 < (Fintype.card U : ℝ) := by exact_mod_cast Fintype.card_pos
  have hs (i : U) : 0 < ((support pos F i).card : ℝ) := by
    exact_mod_cast card_pos.mpr (occupied pos hf i)
  have per (i : U) (hi : i ∈ I) :
      log ((Fintype.card U : ℝ) / k) ≤ log ((Fintype.card U : ℝ) / (support pos F i).card) :=
    log_le_log (div_pos hp (by exact_mod_cast hk))
      (div_le_div_of_nonneg_left hp.le (hs i) (by exact_mod_cast small i hi))
  have nonneg (i : U) :
      0 ≤ log ((Fintype.card U : ℝ) / (support pos F i).card) :=
    log_nonneg ((one_le_div (hs i)).mpr (by exact_mod_cast card_le_univ _))
  have part := sum_le_sum per
  rw [sum_const, nsmul_eq_mul] at part
  exact part.trans ((sum_le_univ_sum_of_nonneg nonneg).trans (volume pos inj F hf))

variable [Fintype W] [Nonempty W] [Fintype A] [Nonempty A]

omit [DecidableEq U] in
/-- Adding the exceptional-index set costs one more bit per position. -/
lemma three_labels (words : Fintype.card W = (Fintype.card U).factorial)
    (budget : Fintype.card A = 2 ^ Fintype.card U) :
    log ((Fintype.card U : ℝ)^Fintype.card U /
      ((Fintype.card W : ℝ) / Fintype.card ((A × Finset U) × Finset U))) ≤
      Fintype.card U * (1 + 3 * log 2) := by
  classical
  have base := label_loss words budget
  have wh : 0 < (Fintype.card W : ℝ) := by exact_mod_cast Fintype.card_pos
  have ah : 0 < (Fintype.card (A × Finset U) : ℝ) := by exact_mod_cast Fintype.card_pos
  have uh : 0 < (Fintype.card U : ℝ) := by exact_mod_cast Fintype.card_pos
  have th : 0 < (2 : ℝ)^Fintype.card U := by positivity
  rw [Fintype.card_prod, Fintype.card_finset, Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat,
    log_div (pow_pos uh _).ne' (div_pos wh (mul_pos ah th)).ne',
    log_div wh.ne' (mul_pos ah th).ne', log_mul ah.ne' th.ne', log_pow 2]
  rw [log_div (pow_pos uh _).ne' (div_pos wh ah).ne', log_div wh.ne' ah.ne'] at base
  linarith only [base]

/-- Equation (7), weighted by the sizes of the cells, including empty ones. -/
theorem total_marks (pos : W → U → U) (inj : Function.Injective pos)
    (words : Fintype.card W = (Fintype.card U).factorial)
    (budget : Fintype.card A = 2 ^ Fintype.card U)
    (S : U → Finset U) (k : ℕ) (hk : 0 < k) (M : ℝ) (miss : misses S k M)
    (a : W → A) (G : W → Finset U) (D : A → U → Finset U) :
    let I := fun x => marked S k M (D (a x)) (G x) (pos x)
    (∑ x, ((I x).card : ℝ)) * log ((Fintype.card U : ℝ) / k) ≤
      Fintype.card W * (Fintype.card U * (1 + 3 * log 2)) := by
  classical
  intro I
  let g := fun x => ((a x, G x), I x)
  let F := fun y => univ.filter fun x => g x = y
  let h := Fintype.card U
  have hp : 0 < (h : ℝ) := by exact_mod_cast Fintype.card_pos
  have per (y : (A × Finset U) × Finset U) :
      (∑ x ∈ F y, ((I x).card : ℝ) * log ((h : ℝ) / k)) ≤
        (F y).card * log ((h : ℝ)^h / (F y).card) := by
    by_cases ful : (F y).Nonempty
    · have eq (x : W) (hx : x ∈ F y) : (a x, G x) = y.1 ∧ I x = y.2 :=
        Prod.mk.inj (show ((a x, G x), I x) = (y.1, y.2) from (mem_filter.mp hx).2)
      have small (i : U) (hi : i ∈ y.2) : (support pos (F y) i).card ≤ k := by
        apply le_trans _ (rare_lt S k M hk miss (demands (D y.1.1) y.1.2 i)).le
        apply card_le_card
        intro u hu
        obtain ⟨x,hx,rfl⟩ := mem_image.mp hu
        obtain ⟨ha, he⟩ := eq x hx
        have hg := Prod.mk.inj (show (a x, G x) = (y.1.1, y.1.2) from ha)
        rw [← he] at hi
        rw [← hg.1, ← hg.2]
        exact (mem_filter.mp hi).2
      calc
        _ = ∑ _x ∈ F y, (y.2.card : ℝ) * log ((h : ℝ) / k) :=
          sum_congr rfl fun x hx => by rw [(eq x hx).2]
        _ = (F y).card * ((y.2.card : ℝ) * log ((h : ℝ) / k)) := by rw [sum_const, nsmul_eq_mul]
        _ ≤ _ := mul_le_mul_of_nonneg_left (marked_volume pos inj k hk (F y) ful y.2 small)
          (Nat.cast_nonneg _)
    · simp [not_nonempty_iff_eq_empty.mp ful]
  have total := sum_le_sum (s := univ) fun y _ => per y
  unfold F at total
  rw [sum_fiberwise univ g (fun x => ((I x).card : ℝ) * log ((h : ℝ) / k)), ← sum_mul] at total
  exact total.trans ((mean_loss g _ (pow_pos hp h)).trans
    (mul_le_mul_of_nonneg_left (three_labels words budget) (Nat.cast_nonneg _)))

end Volume

section Protocol
variable [Fintype W] [Nonempty W] [Fintype U] [Nonempty U] [DecidableEq U]
    [Fintype A] [Nonempty A]

theorem all_flags (pos : W → U → U) (inj : Function.Injective pos)
    (words : Fintype.card W = (Fintype.card U).factorial)
    (budget : Fintype.card A = 2 ^ Fintype.card U)
    (S : U → Finset U) (k : ℕ) (hk : 0 < k) (kh : k < Fintype.card U)
    (M : ℝ) (hM : 0 ≤ M) (miss : misses S k M)
    (a : W → A) (G : W → Finset U) (D : A → U → Finset U) (b L : ℝ)
    (large : ∀ x j, j ∈ G x → L ≤ (D (a x) j).card)
    (hits : ∀ x j, j ∈ G x → (∑ i ∈ D (a x) j, bit (pos x i ∈ S j)) ≤ 2*b) :
    (L - 2*b*k) * (∑ x, ((G x).card : ℝ)) ≤
      Fintype.card W * (Fintype.card U : ℝ) *
      (M + Fintype.card U * (1 + 3 * log 2) / log ((Fintype.card U : ℝ) / k)) := by
  have bound := sum_le_sum (s := univ) fun x _ =>
    charge S k M hM (D (a x)) (G x) (pos x) b L (large x) (hits x)
  rw [← mul_sum, sum_add_distrib, sum_const, card_univ, nsmul_eq_mul, ← mul_sum] at bound
  have hl : 0 < log ((Fintype.card U : ℝ) / k) :=
    log_pos ((one_lt_div (show 0 < (k : ℝ) by exact_mod_cast hk)).mpr (by exact_mod_cast kh))
  have marks := (le_div_iff₀ hl).mpr (total_marks pos inj words budget S k hk M miss a G D)
  apply bound.trans
  refine (add_le_add le_rfl (mul_le_mul_of_nonneg_left marks (Nat.cast_nonneg _))).trans ?_
  exact le_of_eq (by ring)

variable [Fintype T] [Nonempty T] [Fintype R]

/-- Equation (1) at a fixed tape with the neighborhood and ball counts
as hypotheses. T is the table space and R the report space. The reader
can use all of x. On permutations the value wrong counts wrong rows. -/
theorem converse (pos : W → U → U) (inj : Function.Injective pos)
    (words : Fintype.card W = (Fintype.card U).factorial)
    (budget : Fintype.card A = 2 ^ Fintype.card U)
    (S : U → Finset U) (k : ℕ) (hk : 0 < k) (kh : k < Fintype.card U)
    (M b L B p : ℝ) (hM : 0 ≤ M) (miss : misses S k M) (hl : 2*b*k < L)
    (hb : 0 ≤ B) (table : T → U → Bool)
    (ball : ∀ t, ∑ t', bit (¬ L ≤ ((different table t t').card : ℝ)) ≤ B)
    (a : W → A) (r : A → U → T → R) (read : W → U → R → U → Bool)
    (ok : W → U → T → Prop)
    (correct : ∀ x j t, ok x j t → OneMiss.wrong pos S table read x j (r (a x) j t) t ≤ b)
    (avg : (∑ j, ∑ x, ∑ t, bit (ok x j t)) =
      (Fintype.card U : ℝ) * Fintype.card W * Fintype.card T * p) :
    p^2 ≤ Fintype.card R * B / Fintype.card T +
      (M + Fintype.card U * (1 + 3 * log 2) / log ((Fintype.card U : ℝ) / k)) /
      (L - 2*b*k) := by
  classical
  let far := fun t t' => L ≤ ((different table t t').card : ℝ)
  obtain ⟨z, lower⟩ := select_pairs a ok far r B p hb ball avg
  let G := active a ok far r z
  let D := fun c j => different table (z c j).1 (z c j).2
  have large (x : W) (j : U) (hj : j ∈ G x) : L ≤ (D (a x) j).card :=
    (mem_filter.mp hj).2.1
  have hits (x : W) (j : U) (hj : j ∈ G x) :
      (∑ i ∈ D (a x) j, bit (pos x i ∈ S j)) ≤ 2*b := by
    obtain ⟨_, same, h₁, h₂⟩ := (mem_filter.mp hj).2
    have left := correct x j _ h₁
    have right := correct x j _ h₂
    rw [same] at left
    rw [two_mul]
    exact (OneMiss.disputed pos S table read x j _ _ _).trans (add_le_add left right)
  have upper := all_flags pos inj words budget S k hk kh M hM miss a G D b L large hits
  have hp : 0 < (Fintype.card U : ℝ) := by exact_mod_cast Fintype.card_pos
  have wp : 0 < (Fintype.card W : ℝ) := by exact_mod_cast Fintype.card_pos
  have tp : 0 < (Fintype.card T : ℝ) := by exact_mod_cast Fintype.card_pos
  have lp := sub_pos.mpr hl
  have lo := mul_le_mul_of_nonneg_left lower lp.le
  have up := mul_le_mul_of_nonneg_left upper tp.le
  unfold G at up
  rw [div_add_div _ _ tp.ne' lp.ne', le_div_iff₀ (mul_pos tp lp)]
  apply le_of_mul_le_mul_left _ (mul_pos hp wp)
  linarith only [lo, up]

end Protocol
end

#print axioms cover
#print axioms rare_lt
#print axioms degree_nn
#print axioms by_index
#print axioms bit_count
#print axioms charge
#print axioms marked_volume
#print axioms three_labels
#print axioms total_marks
#print axioms all_flags
#print axioms converse

end IntermediateLoss
