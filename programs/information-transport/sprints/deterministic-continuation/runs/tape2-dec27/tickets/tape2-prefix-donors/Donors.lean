import Mathlib.Analysis.MeanInequalities

/- The finite projection bound in cover.md. No probability space or asymptotics
   needed. Split the support at a binary question read by c of the columns. -/
namespace Donors
open Finset

variable {ι X Y : Type} [DecidableEq ι] [DecidableEq Y]

private theorem meanRatio (I G : Finset ι) (sub : G ⊆ I)
    (d : ℝ) (hd : 0 ≤ d) (hw : (G.card : ℝ) * d = 1)
    (x z : ι → ℝ) (hx : ∀ i, 0 ≤ x i) (hz : ∀ i, 0 < z i)
    (le : ∀ i, x i ≤ z i) :
    (∏ i ∈ I, x i ^ d) / (∏ i ∈ I, z i ^ d) ≤ ∑ i ∈ G, d * (x i / z i) := by
  let w : ι → ℝ := fun i => if i ∈ G then d else 0
  have hn : ∀ i, 0 ≤ w i := fun i => by unfold w; split <;> simp [hd]
  have he : ∀ i, w i ≤ d := fun i => by unfold w; split <;> simp [hd]
  have hs : I.filter (· ∈ G) = G := by
    ext i
    simp only [mem_filter, and_iff_right_iff_imp]
    exact fun h => sub h
  have hw' : ∑ i ∈ I, w i = 1 := by
    unfold w
    rw [← sum_filter, hs, sum_const, nsmul_eq_mul, hw]
  have h0 (i : ι) : 0 ≤ x i / z i := div_nonneg (hx i) (hz i).le
  calc
    _ = ∏ i ∈ I, (x i / z i) ^ d := by
      rw [← prod_div_distrib]
      exact prod_congr rfl fun i _ => (Real.div_rpow (hx i) (hz i).le d).symm
    _ ≤ ∏ i ∈ I, (x i / z i) ^ w i :=
      prod_le_prod (fun i _ => Real.rpow_nonneg (h0 i) _)
        (fun i _ => Real.rpow_le_rpow_of_exponent_ge' (h0 i)
          ((div_le_one (hz i)).mpr (le i)) (hn i) (he i))
    _ ≤ ∑ i ∈ I, w i * (x i / z i) :=
      Real.geom_mean_le_arith_mean_weighted I w (fun i => x i / z i)
        (fun i _ => hn i) hw' (fun i _ => h0 i)
    _ = _ := by
      unfold w
      simp only [ite_mul, zero_mul, ← sum_filter, hs]

private theorem splitBound (I G : Finset ι) (sub : G ⊆ I)
    (d : ℝ) (hd : 0 ≤ d) (hw : (G.card : ℝ) * d = 1)
    (x y z : ι → ℝ) (hx : ∀ i, 0 ≤ x i) (hy : ∀ i, 0 ≤ y i)
    (hz : ∀ i, 0 < z i) (lx : ∀ i, x i ≤ z i) (ly : ∀ i, y i ≤ z i)
    (add : ∀ i ∈ G, x i + y i = z i) :
    (∏ i ∈ I, x i ^ d) + (∏ i ∈ I, y i ^ d) ≤ ∏ i ∈ I, z i ^ d := by
  have hpos : 0 < ∏ i ∈ I, z i ^ d :=
    prod_pos fun i _ => Real.rpow_pos_of_pos (hz i) _
  apply (div_le_one hpos).mp
  rw [add_div]
  refine (add_le_add (meanRatio I G sub d hd hw x z hx hz lx)
    (meanRatio I G sub d hd hw y z hy hz ly)).trans ?_
  rw [← sum_add_distrib]
  calc
    _ = ∑ _i ∈ G, d := sum_congr rfl fun i hi => by
      rw [← mul_add, ← add_div, add i hi, div_self (hz i).ne', mul_one]
    _ ≤ 1 := by rw [sum_const, nsmul_eq_mul, hw]

/-- Each unequal pair admits a binary question distinguishable by at least
    c observers. They must answer the question throughout the support. -/
def Features (S : Finset X) (I : Finset ι) (f : ι → X → Y) (c : ℕ) : Prop :=
  ∀ x ∈ S, ∀ y ∈ S, x ≠ y →
    ∃ (b : X → Prop) (G : Finset ι), b x ∧ ¬b y ∧ G ⊆ I ∧ c ≤ G.card ∧
      ∀ i ∈ G, ∀ u ∈ S, ∀ v ∈ S, f i u = f i v → b u → b v

private theorem capacity (S : Finset X) (I : Finset ι) (f : ι → X → Y)
    (c : ℕ) (hc : 0 < c) (h : Features S I f c) :
    (S.card : ℝ) ≤ ∏ i ∈ I, ((S.image (f i)).card : ℝ) ^ (c : ℝ)⁻¹ := by
  classical
  let d := (c : ℝ)⁻¹
  have hd : 0 ≤ d := by unfold d; positivity
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    by_cases h0 : S = ∅
    · subst S
      simp only [card_empty, Nat.cast_zero]
      exact prod_nonneg fun i _ => Real.rpow_nonneg (Nat.cast_nonneg _) _
    have ne := nonempty_iff_ne_empty.mpr h0
    let m (A : Finset X) (i : ι) := ((A.image (f i)).card : ℝ)
    have hz (i : ι) : 0 < m S i := by
      unfold m
      exact_mod_cast card_pos.mpr (ne.image (f i))
    by_cases one : S.card ≤ 1
    · have b : (S.card : ℝ) ≤ 1 := by exact_mod_cast one
      refine b.trans ?_
      rw [← prod_const_one (s := I)]
      apply prod_le_prod (fun _ _ => by simp)
      intro i _
      apply Real.one_le_rpow _ hd
      exact_mod_cast card_pos.mpr (ne.image (f i))
    obtain ⟨x, xs, y, ys, xy⟩ := one_lt_card.mp (lt_of_not_ge one)
    obtain ⟨b, G, bx, by', gs, gc, read⟩ := h x xs y ys xy
    obtain ⟨T, tg, tc⟩ := exists_subset_card_eq gc
    let A := S.filter b
    let B := S.filter fun v => ¬b v
    have sa : A ⊂ S :=
      ⟨filter_subset _ _, fun bad => by' (mem_filter.mp (bad ys)).2⟩
    have sb : B ⊂ S :=
      ⟨filter_subset _ _, fun bad => (mem_filter.mp (bad xs)).2 bx⟩
    have restrict (D : Finset X) (ds : D ⊆ S) : Features D I f c := by
      intro u hu v hv different
      obtain ⟨p, U, pu, pv, us, cu, rd⟩ := h u (ds hu) v (ds hv) different
      exact ⟨p, U, pu, pv, us, cu, fun i hi a ha e he => rd i hi a (ds ha) e (ds he)⟩
    have union : A ∪ B = S := by
      ext a
      simp [A, B, ← and_or_left, Classical.em]
    have disj : Disjoint A B := disjoint_left.mpr fun _ a b' =>
      (mem_filter.mp b').2 (mem_filter.mp a).2
    have add (i : ι) (hi : i ∈ T) : m A i + m B i = m S i := by
      have dis : Disjoint (A.image (f i)) (B.image (f i)) := by
        apply disjoint_left.mpr
        intro z ha hb
        obtain ⟨u, hu, rfl⟩ := mem_image.mp ha
        obtain ⟨v, hv, eq⟩ := mem_image.mp hb
        exact (mem_filter.mp hv).2
          (read i (tg hi) u (sa.1 hu) v (sb.1 hv) eq.symm (mem_filter.mp hu).2)
      unfold m
      rw [← Nat.cast_add, ← card_union_of_disjoint dis, ← image_union, union]
    have le (D : Finset X) (ds : D ⊆ S) (i : ι) : m D i ≤ m S i :=
      Nat.cast_le.mpr (card_le_card (image_subset_image ds))
    have hw : (T.card : ℝ) * d = 1 := by
      rw [tc]
      exact mul_inv_cancel₀ (by positivity)
    have sum : (S.card : ℝ) = (A.card : ℝ) + B.card := by
      rw [← Nat.cast_add, ← card_union_of_disjoint disj, union]
    rw [sum]
    exact (add_le_add (ih A sa (restrict A sa.1)) (ih B sb (restrict B sb.1))).trans
      (splitBound I T (tg.trans gs) d hd hw (m A) (m B) (m S)
        (fun _ => Nat.cast_nonneg _) (fun _ => Nat.cast_nonneg _) hz
        (le A sa.1) (le B sb.1) add)

theorem cover (S : Finset X) (I : Finset ι) (f : ι → X → Y)
    (c : ℕ) (hc : 0 < c) (h : Features S I f c)
    (M : ι → ℕ) (bound : ∀ i ∈ I, (S.image (f i)).card ≤ M i) :
    S.card ^ c ≤ ∏ i ∈ I, M i := by
  have h' := pow_le_pow_left₀ (Nat.cast_nonneg _) (capacity S I f c hc h) c
  rw [← prod_pow] at h'
  have step : ((S.card : ℝ) ^ c) ≤ ∏ i ∈ I, (M i : ℝ) := by
    refine h'.trans (prod_le_prod (fun i _ =>
      pow_nonneg (Real.rpow_nonneg (Nat.cast_nonneg _) _) _) ?_)
    intro i hi
    rw [← Real.rpow_mul_natCast (Nat.cast_nonneg _), inv_mul_cancel₀ (by positivity),
      Real.rpow_one]
    exact_mod_cast bound i hi
  exact_mod_cast step



/-- The flag set may depend arbitrarily on the raw value. Agreement of a
    column message has to decide the indicator of each value it would flag. -/
theorem flagged {Frame Value : Type} (S : Finset X) (I : Finset ι)
    (f : ι → X → Y) (raw : Frame → X → Value)
    (normal : Frame → Value) (seen : Frame → Value → Finset ι)
    (sep : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → ∃ j, raw j x ≠ raw j y)
    (c : ℕ) (hc : 0 < c)
    (freq : ∀ j v, v ≠ normal j → c ≤ (I ∩ seen j v).card)
    (read : ∀ j v, ∀ i ∈ seen j v, ∀ x ∈ S, ∀ y ∈ S,
      f i x = f i y → raw j x = v → raw j y = v)
    (M : ι → ℕ) (bound : ∀ i ∈ I, (S.image (f i)).card ≤ M i) :
    S.card ^ c ≤ ∏ i ∈ I, M i := by
  apply cover S I f c hc _ M bound
  intro x xs y ys ne
  obtain ⟨j, diff⟩ := sep x xs y ys ne
  by_cases eq : raw j x = normal j
  · have dy : raw j y ≠ normal j := fun h => diff (eq.trans h.symm)
    refine ⟨fun z => raw j z ≠ raw j y, I ∩ seen j (raw j y),
      diff, not_not.mpr rfl, inter_subset_left, freq j _ dy, ?_⟩
    intro i hi u us v vs same du dv
    exact du (read j _ i (mem_inter.mp hi).2 v vs u us same.symm dv)
  · refine ⟨fun z => raw j z = raw j x, I ∩ seen j (raw j x),
      rfl, Ne.symm diff, inter_subset_left, freq j _ eq, ?_⟩
    intro i hi
    exact read j _ i (mem_inter.mp hi).2

/-- If full disclosure of all chosen locations refutes every witness, then
    each covered index must have missed at least one of those locations. -/
theorem pointwise {Frame : Type} (A : Finset Frame)
    (covered : Finset ι) (blind : Frame → Finset ι) (r : ℕ)
    (cap : ∀ j ∈ A, (blind j).card ≤ r)
    (exclude : ∀ i, (∀ j ∈ A, i ∉ blind j) → i ∉ covered) :
    covered.card ≤ A.card * r := by
  classical
  have sub : covered ⊆ A.biUnion blind := by
    intro i hi
    by_contra notin
    exact exclude i (fun j hj h => notin (mem_biUnion.mpr ⟨j, hj, h⟩)) hi
  calc
    _ ≤ (A.biUnion blind).card := card_le_card sub
    _ ≤ ∑ j ∈ A, (blind j).card := card_biUnion_le
    _ ≤ ∑ _j ∈ A, r := sum_le_sum cap
    _ = _ := by simp

#print axioms cover
#print axioms flagged
#print axioms pointwise

end Donors
