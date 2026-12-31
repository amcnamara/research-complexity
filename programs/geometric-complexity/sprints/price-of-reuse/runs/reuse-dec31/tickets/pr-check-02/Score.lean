import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
Exact diagonal score for the unit-diagonal ordered matrix. A running
maximum proves the atom bound without a cycle sufficiency theorem.
-/
namespace OrderedScore
open Finset

variable {I : Type*} [LinearOrder I] {e : ℝ}

/-- For 0 < e ≤ 1 the last constraint expresses the reciprocal lower
triangle bound. It is then redundant on the upper triangle and diagonal. -/
def Atom (e : ℝ) (u v : I → ℝ) : Prop :=
  (∀ i, 0 ≤ u i) ∧ (∀ i, 0 ≤ v i) ∧ (∀ i, u i * v i ≤ 1) ∧
  (∀ i j, i < j → u i * v j ≤ e) ∧ (∀ i j, u i * v j * e ≤ 1)

noncomputable def H (e x : ℝ) := min (x / e) (x + 1 - e)

/-- The credit for a record u above m covers the excess over e. -/
theorem step {u v m : ℝ} (he : 0 < e) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (cap : v * e ≤ 1) (diag : u * v ≤ 1) (prev : m * v ≤ e) :
    u * v + H e m ≤ e + H e (max m u) := by
  rcases le_total u m with h | h
  · rw [max_eq_left h]
    exact add_le_add_right ((mul_le_mul_of_nonneg_right h hv).trans prev) _
  rw [max_eq_right h, H, H, add_min e]
  apply le_min
  · have hd : (u - m) * v ≤ (u - m) / e := by
      rw [le_div_iff₀ he, mul_assoc]
      exact mul_le_of_le_one_right (sub_nonneg.mpr h) cap
    rw [sub_div] at hd
    linarith only [hd, prev, min_le_left (m / e) (m + 1 - e)]
  · rcases le_total v 1 with hv1 | hv1
    · have hd := mul_le_of_le_one_right (sub_nonneg.mpr h) hv1
      linarith only [hd, prev, min_le_right (m / e) (m + 1 - e)]
    have hm : m ≤ e := by
      by_cases hm : m ≤ 0
      · exact hm.trans he.le
      exact le_trans (le_mul_of_one_le_right (le_of_not_ge hm) hv1) prev
    have hprod : u * v * (m / e) ≤ u := by
      rw [show u * v * (m / e) = u * (m * v / e) by ring]
      exact mul_le_of_le_one_right hu ((div_le_one he).mpr prev)
    have ha := mul_nonneg (sub_nonneg.mpr diag) (sub_nonneg.mpr ((div_le_one he).mpr hm))
    linarith only [ha, hprod, min_le_left (m / e) (m + 1 - e)]

private theorem running (he : 0 < e) (he1 : e ≤ 1)
    (u v : I → ℝ) (atom : Atom e u v)
    (um : ∀ i, u i ≤ 1) (vm : ∀ i, v i * e ≤ 1) (s : Finset I) :
    ∃ m : ℝ, m ≤ 1 ∧ (m = e * e ∨ ∃ i ∈ s, m = u i) ∧
      (∑ i ∈ s, u i * v i) + e ≤ s.card * e + H e m := by
  obtain ⟨hu, hv, hd, hlt, _⟩ := atom
  induction s using Finset.induction_on_max with
  | h0 =>
    refine ⟨e * e, (mul_le_of_le_one_right he.le he1).trans he1, Or.inl rfl, ?_⟩
    simp only [sum_empty, card_empty, Nat.cast_zero, zero_mul, zero_add, H, mul_div_cancel_right₀ _ he.ne']
    exact le_min le_rfl (by nlinarith [sq_nonneg (1 - e)])
  | step i s hi ih =>
    obtain ⟨m, hm, mem, hsum⟩ := ih
    have prev : m * v i ≤ e := by
      rcases mem with h | ⟨j, hj, h⟩
      · rw [h, mul_assoc, mul_comm e (v i)]
        exact mul_le_of_le_one_right he.le (vm i)
      · rw [h]
        exact hlt j i (hi j hj)
    have recStep := step he (hu i) (hv i) (vm i) (hd i) prev
    refine ⟨max m (u i), max_le hm (um i), ?_, ?_⟩
    · rcases le_total m (u i) with h | h
      · exact Or.inr ⟨i, mem_insert_self _ _, max_eq_right h⟩
      rw [max_eq_left h]
      exact mem.imp_right (fun ⟨j, hj, heq⟩ => ⟨j, mem_insert_of_mem hj, heq⟩)
    · have hnot : i ∉ s := fun h => lt_irrefl _ (hi i h)
      rw [sum_insert hnot, card_insert_of_not_mem hnot, Nat.cast_add, Nat.cast_one]
      linarith only [hsum, recStep]

variable [Fintype I]

noncomputable def budget (n e : ℝ) := 2 * (1 - e) + n * e

theorem trace_bound [Nonempty I] (he : 0 < e) (he1 : e ≤ 1)
    (u v : I → ℝ) (atom : Atom e u v) :
    (∑ i, u i * v i) ≤ budget (Fintype.card I) e := by
  obtain ⟨a, _, top⟩ := exists_max_image univ u univ_nonempty
  have htop (i : I) := top i (mem_univ i)
  by_cases h : 0 < u a
  · let f := fun i => u i / u a
    let g := fun j => u a * v j
    have eq (i j : I) : f i * g j = u i * v j := by
      dsimp [f, g]
      rw [← mul_assoc, div_mul_cancel₀ _ h.ne']
    have fg : Atom e f g := by
      refine ⟨fun i => div_nonneg (atom.1 i) h.le, fun j => mul_nonneg h.le (atom.2.1 j),
        ?_, ?_, ?_⟩
      · exact fun i => (eq i i).le.trans (atom.2.2.1 i)
      · exact fun i j hij => (eq i j).le.trans (atom.2.2.2.1 i j hij)
      · intro i j
        rw [eq]
        exact atom.2.2.2.2 i j
    obtain ⟨m, hm, _, hs⟩ := running he he1 f g fg
      (fun i => (div_le_one h).mpr (htop i)) (fun j => atom.2.2.2.2 a j) univ
    simp only [eq, card_univ] at hs
    have hH : H e m ≤ m + 1 - e := min_le_right _ _
    unfold budget
    linarith only [hs, hm, hH]
  · have hz (i : I) : u i = 0 := le_antisymm ((htop i).trans (le_of_not_gt h)) (atom.1 i)
    simp only [hz, zero_mul, sum_const_zero]
    exact add_nonneg (mul_nonneg (by norm_num) (sub_nonneg.mpr he1))
      (mul_nonneg (Nat.cast_nonneg _) he.le)

omit [Fintype I] in
/-- An explicit product with unit shares at a and b, share e elsewhere. -/
theorem two_full (he : 0 < e) (he1 : e ≤ 1) {a b : I} (hab : a < b) :
    ∃ u v : I → ℝ, Atom e u v ∧ ∀ i, u i * v i =
      e + (if i = a then 1 - e else 0) + (if i = b then 1 - e else 0) := by
  let u := fun i => if i < a then e * e else if i < b then e else 1
  let v := fun i => if i ≤ a then e⁻¹ else if i ≤ b then 1 else e
  have ee := mul_le_of_le_one_right he.le he1
  have hm (i : I) : u i ≤ 1 := by
    dsimp [u]
    split
    · exact ee.trans he1
    · split <;> first | exact he1 | exact le_rfl
  have hu (i : I) : 0 ≤ u i := by dsimp [u]; split_ifs <;> positivity
  have hv (i : I) : 0 ≤ v i := by dsimp [v]; split_ifs <;> positivity
  have hdiag (i : I) : u i * v i =
      e + (if i = a then 1 - e else 0) + (if i = b then 1 - e else 0) := by
    rcases lt_trichotomy i a with ia | rfl | ia
    · simp [u, v, ia, ia.le, ia.ne, (ia.trans hab).ne, mul_assoc, mul_inv_cancel₀ he.ne']
    · simp [u, v, hab, hab.ne, mul_inv_cancel₀ he.ne']
    rcases lt_trichotomy i b with ib | rfl | ib
    · simp [u, v, not_lt_of_ge ia.le, not_le_of_gt ia, ia.ne', ib, ib.le, ib.ne]
    · simp [u, v, not_lt_of_ge ia.le, not_le_of_gt ia, ia.ne']
    · simp [u, v, not_lt_of_ge ia.le, not_le_of_gt ia, ia.ne', not_lt_of_ge ib.le, not_le_of_gt ib, ib.ne']
  refine ⟨u, v, ⟨hu, hv, ?_, ?_, ?_⟩, hdiag⟩
  · intro i
    rw [hdiag]
    by_cases h : i = a
    · simp [h, hab.ne]
    by_cases h' : i = b
    · simp [h', hab.ne']
    simpa only [if_neg h, if_neg h', add_zero] using he1
  · intro i j hij
    by_cases h : j ≤ a
    · simp [u, v, h, hij.trans_le h, mul_assoc, mul_inv_cancel₀ he.ne']
    by_cases h' : j ≤ b
    · simp only [v, if_neg h, if_pos h', mul_one, u, if_pos (hij.trans_le h')]
      split <;> first | exact ee | exact le_rfl
    · simpa only [v, if_neg h, if_neg h'] using mul_le_of_le_one_left he.le (hm i)
  · intro i j
    rw [mul_assoc]
    have h : v j * e ≤ 1 := by
      dsimp [v]
      split_ifs
      · exact (inv_mul_cancel₀ he.ne').le
      · simpa only [one_mul] using he1
      · exact ee.trans he1
    exact (mul_le_of_le_one_left (mul_nonneg (hv j) he.le) (hm i)).trans h

private theorem top_pair (hk : 2 ≤ Fintype.card I) (x : I → ℝ) :
    ∃ a b, a < b ∧ 2 * (∑ i, x i) ≤ Fintype.card I * (x a + x b) := by
  haveI : Nonempty I := Fintype.card_pos_iff.mp (by omega)
  obtain ⟨a, _, ha⟩ := exists_max_image univ x univ_nonempty
  have card : ((univ : Finset I).erase a).card = Fintype.card I - 1 := by
    rw [card_erase_of_mem (mem_univ a), card_univ]
  obtain ⟨b, hb, maxb⟩ := exists_max_image (univ.erase a) x (card_pos.mp (by omega))
  have havg := sum_le_sum maxb
  rw [sum_erase_eq_sub (mem_univ a), sum_const, nsmul_eq_mul, card,
    Nat.cast_sub (by omega), Nat.cast_one] at havg
  have hn : (2 : ℝ) ≤ Fintype.card I := by exact_mod_cast hk
  have htop := mul_nonneg (sub_nonneg.mpr hn) (sub_nonneg.mpr (ha b (mem_univ b)))
  have h : 2 * (∑ i, x i) ≤ Fintype.card I * (x a + x b) := by
    linarith only [havg, htop]
  rcases lt_or_gt_of_ne (mem_erase.mp hb).1 with hba | hba
  · exact ⟨b, a, hba, by rw [add_comm (x b)]; exact h⟩
  · exact ⟨a, b, hba, h⟩

def Feasible (e : ℝ) (x : I → ℝ) : Prop :=
  (∀ i, 0 ≤ x i) ∧ ∀ u v, Atom e u v → ∑ i, x i * (u i * v i) ≤ 1

/-- Exact optimum over all nonnegative diagonal weights against every
dominated nonnegative product, including products with zero factors. -/
theorem exact_score (he : 0 < e) (he1 : e ≤ 1) (hk : 2 ≤ Fintype.card I) :
    IsGreatest {s : ℝ | ∃ x : I → ℝ, Feasible e x ∧ s = ∑ i, x i}
      (Fintype.card I / budget (Fintype.card I) e) := by
  haveI : Nonempty I := Fintype.card_pos_iff.mp (by omega)
  have hn : (0 : ℝ) < Fintype.card I := by exact_mod_cast Fintype.card_pos
  have hb : 0 < budget (Fintype.card I) e :=
    add_pos_of_nonneg_of_pos (mul_nonneg (by norm_num) (sub_nonneg.mpr he1)) (mul_pos hn he)
  constructor
  · refine ⟨fun _ => 1 / budget (Fintype.card I) e, ⟨fun _ => (div_pos one_pos hb).le, ?_⟩, ?_⟩
    · intro u v h
      rw [← mul_sum, one_div, inv_mul_eq_div]
      exact (div_le_one hb).mpr (trace_bound he he1 u v h)
    · rw [sum_const, card_univ, nsmul_eq_mul, one_div, div_eq_mul_inv]
  · rintro _ ⟨x, hx, rfl⟩
    obtain ⟨a, b, hab, havg⟩ := top_pair hk x
    obtain ⟨u, v, atom, diag⟩ := two_full he he1 hab
    have h := hx.2 u v atom
    simp only [diag, mul_add, mul_ite, mul_zero, sum_add_distrib, sum_ite_eq', mem_univ,
      if_true, ← sum_mul] at h
    have h1 := mul_le_mul_of_nonneg_right havg (sub_nonneg.mpr he1)
    have h2 := mul_le_mul_of_nonneg_left h hn.le
    rw [le_div_iff₀ hb, budget]
    linarith only [h1, h2]

#print axioms step
#print axioms trace_bound
#print axioms two_full
#print axioms exact_score

end OrderedScore
