import BatchError

/-! Fixed-tape bound with up to b mistakes. Import the pinned zero-error
proof for table-pair selection and the permutation support count.
Here W denotes words, U indexes slots, rows and table positions, and
A, R and T are private messages, reports and tables, respectively. -/

namespace OneMiss
open Finset BatchError Real
noncomputable section

variable {W U A R T : Type*}

/-- Among n disjoint groups of k positions one can pay at most
an n-th of the total nonnegative cost. -/
lemma cheap_group (w : U → ℝ) (hw : ∀ i, 0 ≤ w i) (k : ℕ) (M : ℝ)
    (n : ℕ) (hn : 0 < n) (D : Finset U) (size : n * k ≤ D.card)
    (cost : (∑ i ∈ D, w i) ≤ n * M) :
    ∃ K ⊆ D, K.card = k ∧ (∑ i ∈ K, w i) ≤ M := by
  classical
  induction n generalizing D with
  | zero => exact False.elim (lt_irrefl _ hn)
  | succ n ih =>
    rw [Nat.succ_mul] at size
    rw [Nat.cast_succ, add_mul, one_mul] at cost
    obtain ⟨K, hK, hk⟩ := exists_subset_card_eq ((Nat.le_add_left k (n*k)).trans size)
    by_cases h : (∑ i ∈ K, w i) ≤ M
    · exact ⟨K, hK, hk, h⟩
    have big := lt_of_not_ge h
    have rest := sum_sdiff hK (f := w)
    by_cases hp : 0 < n
    · have sz : n*k ≤ (D \ K).card := by
        rw [card_sdiff hK, hk]
        exact Nat.le_sub_of_add_le size
      have low : (∑ i ∈ D \ K, w i) ≤ n * M := by linarith only [rest, cost, big]
      obtain ⟨H, hH, hsize, hcost⟩ := ih hp _ sz low
      exact ⟨H, hH.trans sdiff_subset, hsize, hcost⟩
    · have eq := Nat.eq_zero_of_not_pos hp
      rw [eq, Nat.cast_zero, zero_mul, zero_add] at cost
      exact (h ((sum_le_sum_of_subset_of_nonneg hK (fun i _ _ => hw i)).trans cost)).elim

/-- Each passing word hits at most 2b disputed positions. There is
ONE common group of size k entirely avoided by at least half of F. -/
theorem retain_half (F : Finset W) (D : Finset U) (hit : W → U → Prop)
    (b k : ℕ) (hb : 0 < b) (size : 4*b*k ≤ D.card)
    (hits : ∀ x ∈ F, (∑ i ∈ D, bit (hit x i)) ≤ 2 * (b : ℝ)) :
    ∃ K ⊆ D, K.card = k ∧ ∃ H ⊆ F, (F.card : ℝ) ≤ 2 * H.card ∧
      ∀ x ∈ H, ∀ i ∈ K, ¬ hit x i := by
  classical
  let w := fun i => ∑ x ∈ F, bit (hit x i)
  have total := sum_le_sum hits
  rw [sum_const, nsmul_eq_mul, sum_comm] at total
  have cost : (∑ i ∈ D, w i) ≤ ((4*b : ℕ) : ℝ) * (F.card / 2 : ℝ) := by
    unfold w
    push_cast
    linarith only [total]
  obtain ⟨K, hK, hk, bill⟩ := cheap_group w (fun _ => sum_nonneg fun _ _ => bit_nn _)
    k _ (4*b) (by positivity) D size cost
  let safe := fun x => ∀ i ∈ K, ¬ hit x i
  let H := F.filter safe
  refine ⟨K, hK, hk, H, filter_subset _ _, ?_, fun _ hx => (mem_filter.mp hx).2⟩
  have per (x : W) (_ : x ∈ F) :
      (1 : ℝ) ≤ bit (safe x) + ∑ i ∈ K, bit (hit x i) := by
    by_cases h : safe x
    · rw [bit_pos h]
      exact le_add_of_nonneg_right (sum_nonneg fun _ _ => bit_nn _)
    · rw [bit_neg h, zero_add]
      unfold safe at h
      push_neg at h
      obtain ⟨i, hi, hh⟩ := h
      rw [← bit_pos hh]
      exact single_le_sum (f := fun l => bit (hit x l)) (fun _ _ => bit_nn _) hi
  have cover := sum_le_sum per
  rw [sum_const, nsmul_eq_mul, mul_one, sum_add_distrib, sum_comm (s := F) (t := K)] at cover
  have cnt : (∑ x ∈ F, bit (safe x)) = (H.card : ℝ) := by
    calc
      _ = ∑ x ∈ F, if safe x then (1 : ℝ) else 0 :=
        sum_congr rfl fun x _ => by by_cases h : safe x <;> simp [bit, h]
      _ = _ := sum_boole _ _
  rw [cnt] at cover
  unfold w at bill
  linarith only [bill, cover]

section Aggregate
variable [Fintype W] [Fintype U] [Fintype A] [DecidableEq A]
    (a : W → A) (G : W → Finset U)

def cell [DecidableEq U] (c : A) (j : U) :=
  univ.filter fun x => a x = c ∧ j ∈ G x

variable [DecidableEq U]

lemma total_flags :
    (∑ x, ((G x).card : ℝ)) = ∑ j, ∑ c, ((cell a G c j).card : ℝ) := by
  have eq (j : U) : (∑ c, ((cell a G c j).card : ℝ)) =
      ∑ x, if j ∈ G x then (1 : ℝ) else 0 := by
    rw [← sum_fiberwise univ a (fun x => if j ∈ G x then (1 : ℝ) else 0)]
    exact sum_congr rfl fun c _ => by simp [sum_boole, cell, filter_filter]
  simp_rw [eq]
  rw [sum_comm]
  exact sum_congr rfl fun x _ => by simp

/-- Average over the original cells and select a single set of new
flags per word. The avoided positions only depend on message and slot. -/
lemma refine_flags (pos : W → U → U) (S : U → Finset U) (k : ℕ)
    (per : ∀ c j, ∃ H ⊆ cell a G c j, ((cell a G c j).card : ℝ) ≤ 2 * H.card ∧
      (H.Nonempty → ∃ K : Finset U, K.card = k ∧ ∀ x ∈ H, ∀ i ∈ K, pos x i ∉ S j)) :
    ∃ G' : W → Finset U,
      (∑ x, ((G x).card : ℝ)) ≤ 2 * ∑ x, ((G' x).card : ℝ) ∧
      ∀ w j, j ∈ G' w → ∃ K : Finset U, (k : ℝ) ≤ K.card ∧
        ∀ x, a x = a w → j ∈ G' x → ∀ i ∈ K, pos x i ∉ S j := by
  classical
  let H := fun c j => Classical.choose (per c j)
  have hH (c : A) (j : U) : H c j ⊆ cell a G c j ∧
      ((cell a G c j).card : ℝ) ≤ 2 * (H c j).card ∧
      ((H c j).Nonempty → ∃ K : Finset U, K.card = k ∧
        ∀ x ∈ H c j, ∀ i ∈ K, pos x i ∉ S j) :=
    Classical.choose_spec (per c j)
  let G' := fun x => univ.filter fun j => x ∈ H (a x) j
  have eq (c : A) (j : U) : cell a G' c j = H c j := by
    ext x
    constructor
    · intro hx
      obtain ⟨he, hj⟩ := (mem_filter.mp hx).2
      rw [← he]
      exact (mem_filter.mp hj).2
    · intro hx
      have he := (mem_filter.mp ((hH c j).1 hx)).2.1
      exact mem_filter.mpr ⟨mem_univ _, he,
        mem_filter.mpr ⟨mem_univ _, by rw [he]; exact hx⟩⟩
  refine ⟨G', ?_, ?_⟩
  · rw [total_flags a G, total_flags a G', mul_sum]
    apply sum_le_sum
    intro j _
    rw [mul_sum]
    exact sum_le_sum fun c _ => by rw [eq]; exact (hH c j).2.1
  · intro w j hw
    obtain ⟨K, hk, avoid⟩ := (hH (a w) j).2.2 ⟨w, (mem_filter.mp hw).2⟩
    refine ⟨K, by rw [hk], ?_⟩
    intro x he hx
    apply avoid x
    rw [← he]
    exact (mem_filter.mp hx).2

end Aggregate

section Reader
variable [Fintype U]

/-- On a permutation the requested indices count erroneous rows exactly. -/
def wrong (pos : W → U → U) (S : U → Finset U) (table : T → U → Bool)
    (read : W → U → R → U → Bool) (x : W) (j : U) (c : R) (t : T) :=
  ∑ i, bit (pos x i ∈ S j ∧ read x j c i ≠ table t i)

lemma disputed (pos : W → U → U) (S : U → Finset U) (table : T → U → Bool)
    (read : W → U → R → U → Bool) (x : W) (j : U) (c : R) (t t' : T) :
    (∑ i ∈ different table t t', bit (pos x i ∈ S j)) ≤
      wrong pos S table read x j c t + wrong pos S table read x j c t' := by
  unfold wrong
  rw [← sum_add_distrib]
  refine le_trans ?_ (sum_le_univ_sum_of_nonneg (s := different table t t')
    (fun _ => add_nonneg (bit_nn _) (bit_nn _)))
  apply sum_le_sum
  intro i hi
  by_cases h : pos x i ∈ S j
  · rw [bit_pos h]
    by_cases e : read x j c i = table t i
    · have err : read x j c i ≠ table t' i := e ▸ (mem_filter.mp hi).2
      rw [bit_pos (And.intro h err)]
      exact le_add_of_nonneg_left (bit_nn _)
    · rw [bit_pos (And.intro h e)]
      exact le_add_of_nonneg_right (bit_nn _)
  · rw [bit_neg h]
    exact add_nonneg (bit_nn _) (bit_nn _)

variable [Fintype W] [DecidableEq U] [DecidableEq A]

theorem trim (pos : W → U → U) (S : U → Finset U) (table : T → U → Bool)
    (a : W → A) (r : A → U → T → R) (read : W → U → R → U → Bool)
    (ok : W → U → T → Prop) (b k : ℕ) (hb : 0 < b)
    (correct : ∀ x j t, ok x j t → wrong pos S table read x j (r (a x) j t) t ≤ b)
    (z : A → U → T × T) :
    let far := fun t t' => 4*b*k ≤ (different table t t').card
    let G := active a ok far r z
    ∀ c j, ∃ H ⊆ cell a G c j, ((cell a G c j).card : ℝ) ≤ 2 * H.card ∧
      (H.Nonempty → ∃ K : Finset U, K.card = k ∧ ∀ x ∈ H, ∀ i ∈ K, pos x i ∉ S j) := by
  classical
  intro far G c j
  let F := cell a G c j
  by_cases hf : F.Nonempty
  · let t := (z c j).1
    let t' := (z c j).2
    have flags (x : W) (hx : x ∈ F) : far t t' ∧
        r c j t = r c j t' ∧ ok x j t ∧ ok x j t' := by
      obtain ⟨he, hx'⟩ := (mem_filter.mp hx).2
      have flag_x := (mem_filter.mp hx').2
      rw [he] at flag_x
      exact flag_x
    have hits (x : W) (hx : x ∈ F) :
        (∑ i ∈ different table t t', bit (pos x i ∈ S j)) ≤ 2 * (b : ℝ) := by
      obtain ⟨_, same, h₁, h₂⟩ := flags x hx
      have left := correct x j t h₁
      have right := correct x j t' h₂
      have he := (mem_filter.mp hx).2.1
      rw [he, same] at left
      rw [he] at right
      rw [two_mul]
      exact (disputed pos S table read x j (r c j t') t t').trans (add_le_add left right)
    obtain ⟨w, hw⟩ := hf
    obtain ⟨K, _, hk, H, hs, mass, avoid⟩ :=
      retain_half F (different table t t') (fun x i => pos x i ∈ S j)
        b k hb (flags w hw).1 hits
    exact ⟨H, hs, mass, fun _ => ⟨K, hk, avoid⟩⟩
  · refine ⟨F, Subset.rfl, ?_, fun h => (hf h).elim⟩
    change (F.card : ℝ) ≤ 2 * F.card
    simp [not_nonempty_iff_eq_empty.mp hf]

end Reader

section Protocol
variable [Fintype W] [Nonempty W] [Fintype U] [Nonempty U] [DecidableEq U]
    [Fintype T] [Nonempty T] [Fintype A] [Nonempty A] [Fintype R]

/-- Equation (3) for each fixed tape, with the ball and slot estimates
as hypotheses. Even the reader seeing the whole word is covered.
Take b=1 for the ticket. -/
theorem converse (pos : W → U → U) (inj : Function.Injective pos)
    (words : Fintype.card W = (Fintype.card U).factorial)
    (budget : Fintype.card A = 2 ^ Fintype.card U)
    (S : U → Finset U) (u v B p : ℝ)
    (hv : 0 ≤ v) (miss : sparse S u v) (hB : 0 ≤ B)
    (b k : ℕ) (hb : 0 < b) (hk : 0 < k) (table : T → U → Bool)
    (ball : ∀ t, ∑ t', bit (¬ 4*b*k ≤ (different table t t').card) ≤ B)
    (a : W → A) (r : A → U → T → R) (read : W → U → R → U → Bool)
    (ok : W → U → T → Prop)
    (correct : ∀ x j t, ok x j t → wrong pos S table read x j (r (a x) j t) t ≤ b)
    (avg : (∑ j, ∑ x, ∑ t, bit (ok x j t)) =
      (Fintype.card U : ℝ) * Fintype.card W * Fintype.card T * p) :
    p^2 ≤ Fintype.card R * B / Fintype.card T +
      2 * Fintype.card U * (u + v * (1 + 2 * log 2)) / k := by
  classical
  let far := fun t t' => 4*b*k ≤ (different table t t').card
  obtain ⟨z, lower⟩ := select_pairs a ok far r B p hB ball avg
  obtain ⟨H, keep, avoid⟩ := refine_flags a (active a ok far r z) pos S k
    (trim pos S table a r read ok b k hb correct z)
  have upper := label_bound pos inj words budget S u v k hv miss a H avoid
  have hp : 0 < (Fintype.card U : ℝ) := by exact_mod_cast Fintype.card_pos
  have wp : 0 < (Fintype.card W : ℝ) := by exact_mod_cast Fintype.card_pos
  have tp : 0 < (Fintype.card T : ℝ) := by exact_mod_cast Fintype.card_pos
  have kp : 0 < (k : ℝ) := by exact_mod_cast hk
  have lo := mul_le_mul_of_nonneg_left
    (lower.trans (mul_le_mul_of_nonneg_left keep tp.le)) kp.le
  have up := mul_le_mul_of_nonneg_left upper tp.le
  rw [div_add_div _ _ tp.ne' kp.ne', le_div_iff₀ (mul_pos tp kp)]
  apply le_of_mul_le_mul_left _ (mul_pos hp wp)
  linarith only [lo, up]

end Protocol
end

#print axioms cheap_group
#print axioms retain_half
#print axioms total_flags
#print axioms refine_flags
#print axioms disputed
#print axioms trim
#print axioms converse

end OneMiss
